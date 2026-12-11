# Smoke test (2026-12-11, Microsoft Azure Linux 3.0, glibc 2.38)

Unpacked with `tools/unpack_rpms.py` as a normal user (no root, no rpm/tdnf): Fedora 39 sets into one prefix,
Azure Linux 3.0 sets into another (`PATH=azl3/bin:f39/bin`), then each check run once.

| check | result | first output line |
|---|---|---|
| soffice txt -> pdf | PASS | t.pdf 7901 bytes |
| pandoc | PASS | pandoc 3.1.3 |
| pandoc md -> html | PASS | <h1 id="hi">hi</h1> |
| tesseract | PASS | tesseract 5.3.2 |
| graphviz dot -> png | PASS | g.png 3544 bytes |
| antiword | PASS | /tmp/tbx/f39/bin/antiword |
| unrtf | PASS | 0.21.9 |
| xmlstarlet | PASS | compiled against libxml2 2.11.5, linked with 21105 |
| tesseract languages (> 20) | PASS | 22 languages |
| chromium | PASS | Chromium 130.0.6723.116 Fedora Project |
| chromium headless dump-dom | PASS | <p>ok</p> |
| ffmpeg | PASS | ffmpeg version 6.1.2 Copyright (c) 2000-2024 the FFmpeg developers |
| ffmpeg encode mp4 | PASS | t.mp4 6702 bytes |
| sox which + wrapper (diagnostic) | PASS | /tmp/tbx/azl3/bin/sox |
| sox missing libs (diagnostic) | PASS | none missing |
| sox direct, no wrapper (diagnostic) | PASS | rc=124 |
| sox | FAIL (124) |  |
| sox synth -> wav | FAIL (124) |  |
| lame | PASS | LAME 64bits version 3.100 (http://lame.sf.net) |
| flac | PASS | flac 1.4.3 |
| espeak-ng speak -> wav | PASS | e.wav 31640 bytes |
| gst-inspect | PASS | gst-inspect-1.0 version 1.22.12 |
| soundfont | PASS | /tmp/tbx/f39/usr/share/soundfonts/FluidR3_GM.sf2 |
| openscad | PASS | OpenSCAD version 2021.01 |
| openscad cube -> stl | PASS | c.stl 1503 bytes |
| gcc compile + run | PASS | gcc ok |
| g++ compile + run | PASS | g++ ok |
| gfortran | PASS | GNU Fortran (GCC) 13.2.0 |
| cmake | PASS | cmake version 3.30.3 |
| ninja | PASS | 1.11.1 |
| make | PASS | GNU Make 4.4.1 |
| git | PASS | git version 2.45.4 |
| jq | PASS | 1 |
| ripgrep | PASS | ripgrep 13.0.0 |
| zstd | PASS | *** Zstandard CLI (64-bit) v1.5.5, by Yann Collet *** |
| vim | PASS | VIM - Vi IMproved 9.2 (2026 Feb 14, compiled Nov 27 2026 17:17:45) |
| python3 headers | PASS | /tmp/tbx/azl3/usr/include/python3.12/Python.h |
| gdal | FAIL (134) | [0mtimeout: the monitored command dumped core |
| proj | PASS | Rel. 9.2.1, June 1st, 2023 |
| pkg-config finds libxml-2.0 | PASS | 2.11.5 |
| java | PASS | openjdk version "21.0.13.1" 2026-11-17 LTS |
| ruby | PASS | ruby 3.3.14 (2026-11-19 revision f4c37f481b) [x86_64-linux] |
| php | PASS | PHP 8.3.37 (cli) (built: Nov 17 2026 15:30:14) (NTS gcc x86_64) |
| tcl | PASS | 8.6.13 |
| nginx | PASS | nginx version: nginx/1.30.8 |
| httpd | PASS | Server version: Apache/2.4.71 (Unix) |
| Xvfb | PASS | /tmp/tbx/azl3/usr/bin/Xvfb |
| x11vnc | PASS | x11vnc: 0.9.16 lastmod: 2019-01-05 |
| openbox | PASS | Openbox 3.6.1 |
| scrot | PASS | scrot version 1.8.1 |
| font files | PASS | 382 |
| font families | PASS | 222 |
