#!/bin/sh
# fetch_rpms.sh SRC BASE   (root, inside the SRC container: azl3 = Azure Linux 3.0, f39 = Fedora 39)
# For every fetch/requests/<set>@SRC.txt: download the packages + their FULL dependency closure
# (--alldeps), then drop core OS packages that must never be bundled (NEVER) and, for Azure Linux sets, what
# every Azure Linux 3.0 system already has (BASE = names installed in the pristine azurelinux/base/core:3.0 image).
# The requested names themselves are always kept. Result: rpms/SRC/<set>/*.rpm + MANIFEST.txt (one folder per source:
# never unpack Azure Linux and Fedora sets into the same prefix, see rpms/NOTE.md).
set -eu
SRC=$1; BASE=$2; R=$(pwd)
rm -rf "$R"/rpms/*-"$SRC"   # old layout rpms/<set>-SRC (before 2026-12-12)
NEVER='^(glibc|glibc-common|glibc-minimal-langpack|glibc-all-langpacks|glibc-langpack-.*|glibc-gconv-extra|filesystem|setup|basesystem|fedora-.*|generic-release.*|azurelinux-release|azurelinux-repos.*|systemd|systemd-pam|systemd-udev|dbus-broker|tzdata|crypto-policies.*|ca-certificates|libgcc|libstdc\+\+|bash|coreutils.*|kernel|kernel-core|kernel-modules.*|kernel-tools.*|grub2.*|rpm|rpm-libs|dnf.*|tdnf.*|libdnf|python3-dnf.*)$'
for req in "$R"/fetch/requests/*@"$SRC".txt; do
  [ -e "$req" ] || continue
  s=$(basename "$req" .txt); s=${s%@*}
  D="$R/rpms/$SRC/$s"; rm -rf "$D"; mkdir -p "$D"
  names=$(grep -v '^#' "$req" | xargs)
  case $SRC in
    azl3) tdnf -y -q install --downloadonly --alldeps --downloaddir="$D" $names \
            || tdnf -y -q install --downloadonly --downloaddir="$D" $names \
            || for n in $names; do   # one unresolvable package must not cost the whole set
                 tdnf -y -q install --downloadonly --alldeps --downloaddir="$D" "$n" >/dev/null 2>&1 \
                   || tdnf -y -q install --downloadonly --downloaddir="$D" "$n" >/dev/null 2>&1 \
                   || echo "$SRC/$s: could not resolve $n"
               done ;;
    *)    dnf -y -q download --resolve --alldeps --arch=x86_64,noarch --destdir "$D" $names ;;
  esac
  rm -f "$D"/*.src.rpm "$D"/*.i686.rpm
  dropped=0
  for f in "$D"/*.rpm; do
    n=$(rpm -qp --nosignature --qf '%{NAME}' "$f" 2>/dev/null) || continue
    case " $names " in *" $n "*) continue ;; esac
    # Azure Linux sets: skip what every Azure Linux system has. Fedora sets keep their FULL closure (only glibc /
    # core OS dropped) and live in their own prefix, so their programs never mix with Azure Linux libraries.
    if { [ "$SRC" = azl3 ] && grep -qxF "$n" "$BASE"; } || echo "$n" | grep -qE "$NEVER"; then rm -f "$f"; dropped=$((dropped + 1)); fi
  done
  rpm -qp --nosignature --qf '%{NAME}\t%{VERSION}-%{RELEASE}\t%{ARCH}\t%{SIZE}\n' "$D"/*.rpm 2>/dev/null | sort > "$D/MANIFEST.txt"
  echo "$SRC/$s: $(ls "$D"/*.rpm | wc -l) rpms kept, $dropped dropped (base system), $(du -sh "$D" | cut -f1)"
  for n in $names; do grep -q "^$n	" "$D/MANIFEST.txt" || { echo "MISSING requested package $n in $SRC/$s"; case $s in chatgpt-*) ;; *) exit 1 ;; esac; }; done
done
