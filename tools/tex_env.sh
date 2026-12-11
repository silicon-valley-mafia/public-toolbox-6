#!/bin/sh
# tex_env.sh PREFIX - make an unpacked Fedora TeX Live (tools/unpack_rpms.py) usable without root.
# Fedora builds the file database, font maps and format files in its %post/%posttrans scripts, which an
# unpack skips; this does those steps into PREFIX/var/lib/texmf and writes /tmp/tbx-tex.env.
# Then:  . /tmp/tbx-tex.env && pdflatex file.tex
set -e
P=$(cd "$1" && pwd)
T="$P/usr/share/texlive"
V="$P/var/lib/texmf"; mkdir -p "$V/web2c"
CNF=$(find "$T/texmf-dist/web2c" -maxdepth 1 -name texmf.cnf 2>/dev/null | head -1)
[ -n "$CNF" ] || { echo "no texmf.cnf found under $T"; exit 1; }
cat > /tmp/tbx-tex.env <<EOF
export PATH="$P/bin:\$PATH"
export TEXMFCNF="$(dirname "$CNF")"
export TEXMFROOT="$T"
export TEXMFDIST="$T/texmf-dist"
export TEXMFMAIN="$T/texmf-dist"
export TEXMFLOCAL="$T/texmf-local"
export TEXMFSYSVAR="$V" TEXMFVAR="$V"
export TEXMFSYSCONFIG="$V" TEXMFCONFIG="$V"
export TEXMFHOME="\$HOME/texmf"
export TEXMF="{$V,$T/texmf-dist}"
export TEXFORMATS=".:$V/web2c//"
export TEXFONTMAPS=".:$V/fonts/map//:$T/texmf-dist/fonts/map//"
export TEXMFDBS="$V:$T/texmf-dist"
export XDG_CONFIG_HOME="$V/xdg"
EOF
# xdvipdfmx (xelatex) asks libpaper for paper sizes; libpaper reads /etc/paperspecs, which an unpack doesn't
# provide: give it the prefix's copy (or a minimal one) through XDG_CONFIG_HOME.
mkdir -p "$V/xdg"
PS=$(find "$P/etc" "$P/usr/share" -maxdepth 3 -name paperspecs 2>/dev/null | head -1)
if [ -n "$PS" ]; then cp "$PS" "$V/xdg/paperspecs"; else printf 'a4,210,297,mm\nletter,8.5,11,in\nlegal,8.5,14,in\na3,297,420,mm\na5,148,210,mm\n' > "$V/xdg/paperspecs"; fi
[ -s "$V/xdg/papersize" ] || echo a4 > "$V/xdg/papersize"
. /tmp/tbx-tex.env
mktexlsr "$T/texmf-dist" "$V" >/dev/null 2>&1 || true
# Font maps: Fedora enables each installed package's map with updmap-sys in %post (its shipped updmap.cfg also
# names maps of packages that are not installed, which makes updmap stop). Build updmap.cfg from the map files
# that really exist, then generate pdftex.map / kanjix.map / psfonts.map into the var tree.
CFG="$V/web2c/updmap.cfg"
{
  echo "LW35 URWkb"; echo "dvipsPreferOutline true"; echo "pdftexDownloadBase14 true"; echo "dvipdfmxDownloadBase14 true"
  find "$T/texmf-dist/fonts/map/dvips" -name '*.map' 2>/dev/null | xargs -n1 basename 2>/dev/null | sort -u \
    | grep -vE '^(pdftex.*|psfonts.*|ps2pk.*|download35|builtin35|dvipdfm.*|kanjix|updmap.*|dvips.*|ttfonts)\.map$' | sed 's/^/Map /'
} > "$CFG"
echo "updmap.cfg: $(grep -c '^Map ' "$CFG") maps"
updmap-sys --cnffile "$CFG" --dvipdfmxoutputdir "$V/fonts/map/dvipdfmx/updmap" \
  --dvipsoutputdir "$V/fonts/map/dvips/updmap" --pdftexoutputdir "$V/fonts/map/pdftex/updmap" \
  >/tmp/updmap.log 2>&1 && echo "font maps built" || echo "updmap-sys failed (see /tmp/updmap.log): $(grep -iE 'error|fatal|not found' /tmp/updmap.log | head -3)"
mktexlsr "$V" >/dev/null 2>&1 || true
# Formats: build pdflatex / xelatex / lualatex straight from their .ini files (no fmtutil.cnf needed).
cd "$V/web2c"
pdftex -ini -etex -interaction=nonstopmode -jobname=pdflatex -progname=pdflatex -translate-file=cp227.tcx '*pdflatex.ini' >/tmp/fmt-pdflatex.log 2>&1 \
  && echo "pdflatex.fmt built" || { echo "pdflatex.fmt FAILED"; tail -5 /tmp/fmt-pdflatex.log; exit 1; }
pdftex -ini -etex -interaction=nonstopmode -jobname=pdftex -progname=pdftex -translate-file=cp227.tcx '*pdfetex.ini' >/dev/null 2>&1 || true
xetex -ini -etex -interaction=nonstopmode -jobname=xelatex -progname=xelatex '*xelatex.ini' >/tmp/fmt-xelatex.log 2>&1 \
  && echo "xelatex.fmt built" || echo "xelatex.fmt failed (optional)"
mkdir -p luahbtex
luahbtex -ini -interaction=nonstopmode -jobname=lualatex -progname=lualatex lualatex.ini >/tmp/fmt-lualatex.log 2>&1 \
  && mv -f lualatex.fmt luahbtex/ 2>/dev/null && echo "lualatex.fmt built" || echo "lualatex.fmt failed (optional)"
mkdir -p pdftex xetex; mv -f pdflatex.fmt pdftex.fmt pdftex/ 2>/dev/null || true; mv -f xelatex.fmt xetex/ 2>/dev/null || true
mktexlsr "$V" >/dev/null 2>&1 || true
echo "ready: . /tmp/tbx-tex.env"
