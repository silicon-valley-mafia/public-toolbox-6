# public-toolbox-6 - RPM sets for Azure Linux 3.0 (overflow of public-toolbox-5)

Type: **RPMs** (same type as [public-toolbox-5](https://github.com/silicon-valley-mafia/public-toolbox-5)). This repo
holds the **ChatGPT-sandbox sets**: RPM equivalents of the Debian 13 packages found in the ChatGPT sandbox
(inventory 2026-12-11). They moved here from public-toolbox-5 on 2026-12-12 to keep that repo small.

| Folder | What |
|---|---|
| `rpms/azl3/chatgpt-*/` | sets from the Azure Linux 3.0 repos (use these first) |
| `rpms/f39/chatgpt-*/` | sets from Fedora 39 (same glibc 2.38) where Azure Linux has no package |
| `rpms/NOTE.md` | never unpack azl3 and f39 sets into the same prefix |
| `fetch/` | request lists, `candidates.txt` (chatgpt rows), fetch + size scripts |
| `tools/unpack_rpms.py` | unpack a set as a normal user (no root, no rpm/tdnf) |
| `tree.txt` | full file tree with sizes |

Unpack: `python3 tools/unpack_rpms.py rpms/azl3/chatgpt-dev ~/tbx/azl3` (then `PATH=~/tbx/azl3/bin:$PATH`).
The core sets (runtime, office, texlive, fonts, Icarus, Graphviz) stay in public-toolbox-5. The ChatGPT sets here are
full closures and run **on their own**: the smoke test unpacks only this repo (Azure Linux 3.0, normal user) and
passes every check - LibreOffice, pandoc, tesseract (22 languages), Chromium headless, ffmpeg, sox, OpenSCAD,
gcc/g++/gfortran, cmake, GDAL, Java 21, Ruby, PHP, nginx, httpd, Xvfb, fonts ... - see `rpms/SMOKE-azl3.md`.

**Own pipeline** (same as public-toolbox-5): edit `fetch/candidates.txt` -> `discover.yml` writes
`fetch/requests/` + `rpms/MAPPING.md` -> `fetch-rpm.yml` fetches + smoke-tests (`fetch/checks/chatgpt.txt`).
Source rule: Azure Linux 3.0 first, then Fedora 39; a first word `@f39` in a candidates row pins the source when the
preferred one lists a package but cannot install it (gdal: Azure Linux lacks gpsbabel; sox: Azure Linux build hangs).

**Rules:** every file < 100 MB - bigger files are split into 95 MB parts
(`cat <file>.part?? > <file> && sha256sum -c <file>.parts.sha256`); repo cap 5 GB, then the type continues in the next
free `public-toolbox-N`. Index of all toolboxes:
[public-toolbox-index](https://github.com/silicon-valley-mafia/public-toolbox-index).
