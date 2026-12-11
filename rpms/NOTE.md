# rpms/ - one folder per source

| Folder | Built for | Comes from |
|---|---|---|
| `azl3/<set>/` | Azure Linux 3.0 (glibc 2.38) | Azure Linux 3.0 repos (base + extended) |
| `f39/<set>/` | same machine, when Azure Linux has no package | Fedora 39 archive (also glibc 2.38) |

Sets: `office`, `texlive`, `runtime`, `fonts`, `graphviz`, `icarus` (not every set exists in both folders).
Each set folder holds the RPMs + `MANIFEST.txt` (name, version, arch, size). Which deb maps to which RPM: `MAPPING.md`.

**Rule: never unpack an `azl3` set and an `f39` set into the same prefix.** Both distros ship libraries with the
same file names but different builds; mixed in one folder, programs load the wrong one and crash (smoke round 1).
Unpack each source into its own prefix and put both on PATH, Azure Linux first:

```sh
for s in rpms/azl3/*/; do python3 tools/unpack_rpms.py "$s" ~/tbx/azl3; done
for s in rpms/f39/*/;  do python3 tools/unpack_rpms.py "$s" ~/tbx/f39;  done
export PATH="$HOME/tbx/azl3/bin:$HOME/tbx/f39/bin:$PATH"
```

Fonts are shared: `unpack_rpms.py --fix` points each prefix's fontconfig at its sibling prefix too.
With root you can instead `tdnf install ./rpms/azl3/<set>/*.rpm` (Azure Linux sets only).
Every file here is under 100 MB; bigger RPMs are split into `.partNN` files that `unpack_rpms.py` joins.
