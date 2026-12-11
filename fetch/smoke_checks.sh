#!/bin/sh
# smoke_checks.sh: unpack the sets as a normal user, ONE PREFIX PER SOURCE (no root, no rpm/tdnf):
#   rpms/f39/<set>  -> $PF (= $P/f39)      rpms/azl3/<set> -> $PA (= $P/azl3)
# so every program only sees libraries of its own distro (fonts are shared via fontconfig), then run each
# "name | command" line of fetch/checks/*.txt and write rpms/SMOKE-azl3.md. Never fails the job: the table is
# the result. Commands can use $P, $PA, $PF and $R (repo root).
R=$(pwd); P=/tmp/tbx; PA=$P/azl3; PF=$P/f39; rm -rf "$P"; export R P PA PF
mkdir -p "$PA" "$PF"; touch "$PA/.tbx-prefix" "$PF/.tbx-prefix"
OUT="$R/rpms/SMOKE-azl3.md"
for s in "$R"/rpms/f39/*/ "$R"/rpms/azl3/*/; do
  [ -d "$s" ] || continue
  case $s in */rpms/f39/*) dst=$PF ;; *) dst=$PA ;; esac
  python3 "$R/tools/unpack_rpms.py" "${s%/}" "$dst" > /tmp/unpack.log 2>&1 \
    && echo "${s#$R/rpms/}: $(grep -m1 '^unpacked' /tmp/unpack.log)" || echo "UNPACK FAILED $(basename "$s"): $(tail -c 400 /tmp/unpack.log)"
done
for d in "$PF" "$PA"; do python3 "$R/tools/unpack_rpms.py" --fix "$d" > /dev/null 2>&1; done   # fonts of both prefixes
PATH="$PA/bin:$PF/bin:$PATH"; export PATH
W=/tmp/smoke; rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 0
{
  echo "# Smoke test ($(date -u +%F), $(. /etc/os-release; echo "$PRETTY_NAME"), glibc $(ldd --version 2>&1 | head -1 | grep -oE '[0-9]+\.[0-9]+$'))"
  echo
  echo "Unpacked with \`tools/unpack_rpms.py\` as a normal user (no root, no rpm/tdnf): Fedora 39 sets into one prefix,"
  echo "Azure Linux 3.0 sets into another (\`PATH=azl3/bin:f39/bin\`), then each check run once."
  echo
  echo "| check | result | first output line |"
  echo "|---|---|---|"
} > "$OUT"
(cd "$R" && cat fetch/checks/*.txt) | grep -v '^[[:space:]]*#' | grep '|' | while IFS='|' read -r name cmd; do
  name=$(echo "$name" | xargs)
  out=$(timeout 300 sh -c "$cmd" 2>&1 < /dev/null); rc=$?
  if [ $rc -eq 0 ]; then res=PASS; pick="head -1"; else res="FAIL ($rc)"; pick="tail -1"; fi
  line=$(printf '%s' "$out" | grep -v '^[[:space:]]*$' | $pick | cut -c1-180 | tr '|' '/')
  echo "| $name | $res | $line |" | tee -a "$OUT"
  [ $rc -eq 0 ] || { echo "::group::$name output (first 20 + last 20 lines)"; printf '%s\n' "$out" | head -20; echo ...; printf '%s\n' "$out" | tail -20; echo "::endgroup::"; }
done
exit 0
