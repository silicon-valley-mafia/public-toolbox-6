# RPM discovery

Available names: Azure Linux 3.0 7231, AlmaLinux 9 + EPEL + CRB 34417, Fedora 39 69397.

Of 291 deb packages: 167 found in Azure Linux 3.0, 92 only in EL9, 27 only in Fedora 39, 5 in none.

None: preview-latex-style, libreoffice-report-builder, libreoffice-script-provider-bsh, libreoffice-script-provider-js, libreoffice-sdbc-firebird

| set | deb | Azure Linux 3.0 | AlmaLinux 9 / EPEL | Fedora 39 |
|---|---|---|---|---|
| office | libreoffice-writer | - | libreoffice-writer | libreoffice-writer |
| office | libreoffice-calc | - | libreoffice-calc | libreoffice-calc |
| office | libreoffice-impress | - | libreoffice-impress | libreoffice-impress |
| office | libreoffice-draw | - | libreoffice-draw | libreoffice-draw |
| office | libreoffice-java-common | - | libreoffice-core | libreoffice-core |
| office | libreoffice-style-colibre | - | libreoffice-x11 libreoffice-core | libreoffice-x11 libreoffice-core |
| office | python3-uno | - | libreoffice-pyuno | libreoffice-pyuno |
| office | fonts-opensymbol | - | libreoffice-opensymbol-fonts | libreoffice-opensymbol-fonts |
| office | pandoc | - | pandoc | pandoc |
| office | poppler-utils | - | poppler-utils | poppler-utils |
| office | qpdf | qpdf | qpdf | qpdf |
| office | pdftk-java | - | pdftk-java | pdftk-java |
| office | wkhtmltopdf | - | - | wkhtmltopdf |
| office | tesseract-ocr | - | tesseract | tesseract |
| office | tesseract-ocr-eng | - | tesseract-langpack-eng | tesseract-langpack-eng |
| office | tesseract-ocr-osd | - | tesseract-osd | tesseract-osd |
| office | imagemagick | - | ImageMagick | ImageMagick |
| office | graphviz | graphviz | graphviz | graphviz |
| office | hunspell-en-us | hunspell-en-US hunspell-en | hunspell-en-US hunspell-en | hunspell-en-US hunspell-en |
| office | openjdk-21-jre-headless | msopenjdk-21 | java-21-openjdk-headless | java-21-openjdk-headless |
| office | default-jre-headless | msopenjdk-21 | java-21-openjdk-headless | java-21-openjdk-headless |
| office | libpdfbox-java | - | - | pdfbox |
| office | libfontbox-java | - | - | fontbox pdfbox |
| office | libbcprov-java | - | bouncycastle | bouncycastle |
| office | libcommons-lang3-java | apache-commons-lang3 | apache-commons-lang3 | apache-commons-lang3 |
| office | libcommons-logging-java | apache-commons-logging | apache-commons-logging | apache-commons-logging |
| texlive | texlive-base | - | texlive-base texlive-scheme-basic texlive | texlive-base texlive-scheme-basic texlive |
| texlive | texlive-binaries | - | texlive-kpathsea texlive-lib texlive | texlive-kpathsea texlive-lib texlive |
| texlive | texlive-latex-base | - | texlive-latex texlive-collection-latex | texlive-latex texlive-collection-latex |
| texlive | texlive-latex-recommended | - | texlive-collection-latexrecommended | texlive-collection-latexrecommended |
| texlive | texlive-latex-extra | - | - | texlive-collection-latexextra |
| texlive | texlive-fonts-recommended | - | texlive-collection-fontsrecommended | texlive-collection-fontsrecommended |
| texlive | texlive-pictures | - | texlive-pgf | texlive-collection-pictures texlive-pgf |
| texlive | texlive-plain-generic | - | - | texlive-collection-plaingeneric |
| texlive | texlive-science | - | - | texlive-collection-mathscience |
| texlive | texlive-xetex | - | texlive-xetex texlive-collection-xetex | texlive-xetex texlive-collection-xetex |
| texlive | texlive-lang-greek | - | - | texlive-collection-langgreek |
| texlive | latexmk | - | latexmk | latexmk |
| texlive | lmodern | - | texlive-lm | texlive-lm |
| texlive | fonts-lmodern | - | texlive-lm | texlive-lm |
| texlive | fonts-texgyre | - | texlive-tex-gyre | texlive-tex-gyre |
| texlive | tipa | - | texlive-tipa | texlive-tipa |
| texlive | preview-latex-style | - | - | - |
| texlive | t1utils | t1utils | t1utils | t1utils |
| texlive | teckit | teckit | teckit | teckit |
| texlive | tex-common | - | texlive-base | texlive-base |
| runtime | ffmpeg | - | ffmpeg-free | ffmpeg-free |
| runtime | gstreamer1.0-libav | - | gstreamer1-plugin-libav | gstreamer1-plugin-libav |
| runtime | gstreamer1.0-plugins-base | gstreamer1-plugins-base | gstreamer1-plugins-base | gstreamer1-plugins-base |
| runtime | gstreamer1.0-plugins-good | - | gstreamer1-plugins-good | gstreamer1-plugins-good |
| runtime | gstreamer1.0-plugins-bad | - | gstreamer1-plugins-bad-free | gstreamer1-plugins-bad-free |
| runtime | gstreamer1.0-tools | gstreamer1 | gstreamer1 | gstreamer1 |
| runtime | build-essential | gcc gcc-c++ make glibc-devel kernel-headers | gcc gcc-c++ make glibc-devel kernel-headers | gcc gcc-c++ make glibc-devel kernel-headers |
| runtime | gcc | gcc | gcc | gcc |
| runtime | g++ | gcc-c++ | gcc-c++ | gcc-c++ |
| runtime | make | make | make | make |
| runtime | pkg-config | pkgconf pkgconf-pkg-config | pkgconf pkgconf-pkg-config | pkgconf pkgconf-pkg-config |
| runtime | dpkg-dev | dpkg-dev dpkg | dpkg-dev dpkg | dpkg-dev dpkg |
| runtime | patch | patch | patch | patch |
| runtime | binutils | binutils | binutils | binutils |
| runtime | git | git | git | git |
| runtime | curl | curl | curl | curl |
| runtime | wget | wget | wget wget2 | wget wget2 |
| runtime | zip | zip | zip | zip |
| runtime | unzip | unzip | unzip | unzip |
| runtime | xz-utils | xz | xz | xz |
| runtime | bzip2 | bzip2 | bzip2 | bzip2 |
| runtime | file | file | file | file |
| runtime | bc | bc | bc | bc |
| runtime | xxd | vim-extra vim | vim-common | xxd vim-common |
| runtime | netcat-openbsd | nmap-ncat | nmap-ncat netcat | nmap-ncat netcat |
| runtime | openssl | openssl | openssl | openssl |
| runtime | gnupg | gnupg2 | gnupg2 | gnupg2 |
| runtime | xvfb | xorg-x11-server-Xvfb | xorg-x11-server-Xvfb | xorg-x11-server-Xvfb |
| runtime | xauth | xorg-x11-xauth | xorg-x11-xauth | xorg-x11-xauth |
| runtime | x11-xkb-utils | xorg-x11-xkb-utils | setxkbmap xkbcomp | setxkbmap xkbcomp |
| runtime | xdg-utils | xdg-utils | xdg-utils | xdg-utils |
| runtime | libxml2-utils | libxml2 | libxml2 | libxml2 |
| runtime | lp-solve | lpsolve | lpsolve | lpsolve |
| runtime | python3-dev | python3-devel | python3-devel | python3-devel |
| runtime | python3-venv | python3 | python3 | python3 |
| runtime | python3-pip | python3-pip | python3-pip | python3-pip |
| runtime | pipx | - | - | pipx |
| runtime | libcairo2-dev | cairo-devel | cairo-devel | cairo-devel |
| runtime | libffi-dev | libffi-devel | libffi-devel | libffi-devel |
| runtime | zlib1g-dev | zlib-devel | zlib-devel | zlib-devel |
| runtime | libpng-dev | libpng-devel | libpng-devel | libpng-devel |
| runtime | libfreetype-dev | freetype-devel | freetype-devel | freetype-devel |
| runtime | libfontconfig-dev | fontconfig-devel | fontconfig-devel | fontconfig-devel |
| runtime | libbz2-dev | bzip2-devel | bzip2-devel | bzip2-devel |
| runtime | libexpat1-dev | expat-devel | expat-devel | expat-devel |
| runtime | uuid-dev | util-linux-devel | libuuid-devel | libuuid-devel |
| runtime | libglib2.0-dev | glib-devel | glib2-devel | glib2-devel glib-devel |
| runtime | libx11-dev | libX11-devel | libX11-devel | libX11-devel |
| runtime | libxext-dev | libXext-devel | libXext-devel | libXext-devel |
| runtime | libxrender-dev | libXrender-devel | libXrender-devel | libXrender-devel |
| runtime | libsm-dev | libSM-devel | libSM-devel | libSM-devel |
| runtime | libpixman-1-dev | pixman-devel | pixman-devel | pixman-devel |
| runtime | libbrotli-dev | brotli-devel | brotli-devel | brotli-devel |
| runtime | libpcre2-dev | pcre2-devel | pcre2-devel | pcre2-devel |
| runtime | libnss3-tools | nss-tools | nss-tools | nss-tools |
| runtime | timgm6mb-soundfont | - | - | fluid-soundfont-gm |
| fonts | fontconfig | fontconfig | fontconfig | fontconfig |
| fonts | fonts-adf-gillius | - | - | adf-gillius-fonts |
| fonts | fonts-crosextra-caladea | google-crosextra-caladea-fonts | google-crosextra-caladea-fonts | google-crosextra-caladea-fonts |
| fonts | fonts-crosextra-carlito | - | google-carlito-fonts | google-carlito-fonts |
| fonts | fonts-dejavu | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts |
| fonts | fonts-dejavu-extra | - | dejavu-lgc-sans-fonts | dejavu-lgc-sans-fonts dejavu-fonts-all |
| fonts | fonts-freefont-ttf | - | gnu-free-sans-fonts gnu-free-serif-fonts gnu-free-mono-fonts gnu-free-fonts-common | gnu-free-sans-fonts gnu-free-serif-fonts gnu-free-mono-fonts gnu-free-fonts-common |
| fonts | fonts-gfs-baskerville | - | - | gfs-baskerville-fonts |
| fonts | fonts-gfs-porson | - | - | gfs-porson-fonts |
| fonts | fonts-inter | - | - | rsms-inter-fonts |
| fonts | fonts-ipafont-gothic | - | - | ipa-gothic-fonts |
| fonts | fonts-liberation | - | liberation-fonts liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts | liberation-fonts liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts |
| fonts | fonts-liberation2 | - | liberation-fonts liberation-sans-fonts | liberation-fonts liberation-sans-fonts |
| fonts | fonts-liberation-sans-narrow | - | liberation-narrow-fonts | liberation-narrow-fonts |
| fonts | fonts-noto-cjk | google-noto-sans-cjk-ttc-fonts google-noto-cjk-fonts | google-noto-sans-cjk-ttc-fonts | google-noto-sans-cjk-fonts |
| fonts | fonts-noto-cjk-extra | google-noto-serif-cjk-ttc-fonts | google-noto-serif-cjk-ttc-fonts | google-noto-serif-cjk-fonts |
| fonts | fonts-noto-color-emoji | google-noto-emoji-color-fonts | google-noto-emoji-color-fonts | google-noto-color-emoji-fonts |
| fonts | fonts-tlwg-loma-otf | - | thai-scalable-loma-fonts | tlwg-loma-fonts |
| fonts | fonts-unifont | - | - | unifont-fonts unifont |
| fonts | fonts-wqy-zenhei | - | - | wqy-zenhei-fonts |
| fonts | xfonts-cyrillic | xorg-x11-fonts-cyrillic | xorg-x11-fonts-cyrillic | xorg-x11-fonts-cyrillic |
| fonts | xfonts-scalable | xorg-x11-fonts-Type1 xorg-x11-fonts-misc | xorg-x11-fonts-Type1 xorg-x11-fonts-misc | xorg-x11-fonts-Type1 xorg-x11-fonts-misc |
| graphviz | graphviz | graphviz | graphviz | graphviz |
| icarus | iverilog | - | iverilog | iverilog |
| icarus | libreadline8 | readline | readline | readline |
| icarus | libtinfo6 | ncurses-libs | ncurses-libs | ncurses-libs |
| icarus | zlib1g | zlib | zlib | zlib |
| icarus | libbz2-1.0 | bzip2-libs | bzip2-libs | bzip2-libs |
| chatgpt-office | libreoffice | - | libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-draw | libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-draw |
| chatgpt-office | libreoffice-base | - | libreoffice-base | libreoffice-base |
| chatgpt-office | libreoffice-math | - | libreoffice-math | libreoffice-math |
| chatgpt-office | libreoffice-gtk3 | - | libreoffice-gtk3 | libreoffice-gtk3 |
| chatgpt-office | libreoffice-nlpsolver | - | - | libreoffice-nlpsolver |
| chatgpt-office | libreoffice-report-builder | - | - | - |
| chatgpt-office | libreoffice-script-provider-bsh | - | - | - |
| chatgpt-office | libreoffice-script-provider-js | - | - | - |
| chatgpt-office | libreoffice-script-provider-python | - | libreoffice-pyuno | libreoffice-pyuno |
| chatgpt-office | libreoffice-sdbc-firebird | - | - | - |
| chatgpt-office | libreoffice-sdbc-postgresql | - | - | libreoffice-postgresql |
| chatgpt-office | libreoffice-wiki-publisher | - | libreoffice-wiki-publisher | libreoffice-wiki-publisher |
| chatgpt-office | pandoc | - | pandoc | pandoc |
| chatgpt-office | antiword | - | - | antiword |
| chatgpt-office | unrtf | - | - | unrtf |
| chatgpt-office | xmlstarlet | xmlstarlet | xmlstarlet | xmlstarlet |
| chatgpt-office | tesseract-ocr | - | tesseract tesseract-langpack-eng tesseract-osd | tesseract tesseract-langpack-eng tesseract-osd |
| chatgpt-office | graphviz | graphviz | graphviz | graphviz |
| chatgpt-office | hunspell-en-us | hunspell-en-US hunspell-en | hunspell-en-US hunspell-en | hunspell-en-US hunspell-en |
| chatgpt-ocrlangs | tesseract-ocr-all | - | tesseract-langpack-deu tesseract-langpack-fra tesseract-langpack-spa tesseract-langpack-ita tesseract-langpack-por tesseract-langpack-rus tesseract-langpack-chi_sim tesseract-langpack-chi_tra tesseract-langpack-jpn tesseract-langpack-kor tesseract-langpack-ara tesseract-langpack-hin tesseract-langpack-tam tesseract-langpack-tel tesseract-langpack-kan tesseract-langpack-mal tesseract-langpack-ben tesseract-langpack-guj tesseract-langpack-mar tesseract-langpack-pan | tesseract-langpack-deu tesseract-langpack-fra tesseract-langpack-spa tesseract-langpack-ita tesseract-langpack-por tesseract-langpack-rus tesseract-langpack-chi_sim tesseract-langpack-chi_tra tesseract-langpack-jpn tesseract-langpack-kor tesseract-langpack-ara tesseract-langpack-hin tesseract-langpack-tam tesseract-langpack-tel tesseract-langpack-kan tesseract-langpack-mal tesseract-langpack-ben tesseract-langpack-guj tesseract-langpack-mar tesseract-langpack-pan |
| chatgpt-browser | chromium | - | chromium chromium-headless | chromium chromium-headless |
| chatgpt-media | ffmpeg | - | ffmpeg-free | ffmpeg-free |
| chatgpt-media | sox | sox | sox | sox |
| chatgpt-media | lame | lame | lame | lame |
| chatgpt-media | flac | flac | flac | flac |
| chatgpt-media | espeak | espeak-ng | espeak-ng | espeak espeak-ng |
| chatgpt-media | gstreamer1.0-plugins-good | - | gstreamer1-plugins-good | gstreamer1-plugins-good |
| chatgpt-media | gstreamer1.0-plugins-bad | - | gstreamer1-plugins-bad-free | gstreamer1-plugins-bad-free |
| chatgpt-media | gstreamer1.0-plugins-ugly | - | gstreamer1-plugins-ugly-free | gstreamer1-plugins-ugly-free |
| chatgpt-media | gstreamer1.0-libav | - | gstreamer1-plugin-libav | gstreamer1-plugin-libav |
| chatgpt-media | timgm6mb-soundfont | - | - | fluid-soundfont-gm |
| chatgpt-media | python3-pyaudio | - | - | python3-pyaudio |
| chatgpt-media | libportaudio2 | - | portaudio | portaudio |
| chatgpt-cad | openscad | - | openscad | openscad |
| chatgpt-cad | openscad-mcad | - | openscad-MCAD | openscad-MCAD |
| chatgpt-dev | build-essential | gcc gcc-c++ make glibc-devel kernel-headers binutils | gcc gcc-c++ make glibc-devel kernel-headers binutils | gcc gcc-c++ make glibc-devel kernel-headers binutils |
| chatgpt-dev | gfortran | - | gcc-gfortran | gcc-gfortran |
| chatgpt-dev | cmake | cmake | cmake | cmake |
| chatgpt-dev | ninja-build | ninja-build | ninja-build | ninja-build |
| chatgpt-dev | autoconf | autoconf | autoconf | autoconf |
| chatgpt-dev | automake | automake | automake | automake |
| chatgpt-dev | libtool | libtool | libtool | libtool |
| chatgpt-dev | swig | swig | swig | swig |
| chatgpt-dev | pkgconf | pkgconf pkgconf-pkg-config | pkgconf pkgconf-pkg-config | pkgconf pkgconf-pkg-config |
| chatgpt-dev | m4 | m4 | m4 | m4 |
| chatgpt-dev | patch | patch | patch | patch |
| chatgpt-dev | pahole | dwarves | dwarves | dwarves |
| chatgpt-dev | git | git | git | git |
| chatgpt-dev | jq | jq | jq | jq |
| chatgpt-dev | ripgrep | ripgrep | ripgrep | ripgrep |
| chatgpt-dev | rsync | rsync | rsync | rsync |
| chatgpt-dev | zip | zip | zip | zip |
| chatgpt-dev | unzip | unzip | unzip | unzip |
| chatgpt-dev | zstd | zstd | zstd | zstd |
| chatgpt-dev | socat | socat | socat | socat |
| chatgpt-dev | netcat-openbsd | nmap-ncat | nmap-ncat | nmap-ncat |
| chatgpt-dev | vim | vim | vim-enhanced | vim-enhanced |
| chatgpt-dev | python3-dev | python3-devel | python3-devel | python3-devel |
| chatgpt-dev | python3-tk | - | python3-tkinter | python3-tkinter |
| chatgpt-dev | pipx | - | - | pipx |
| chatgpt-devlibs | libgdal-dev | gdal-devel | gdal-devel | gdal-devel |
| chatgpt-devlibs | libgeos-dev | geos-devel | geos-devel | geos-devel |
| chatgpt-devlibs | libproj-dev | proj-devel | proj-devel | proj-devel |
| chatgpt-devlibs | proj-bin | proj | proj | proj |
| chatgpt-devlibs | libhdf5-dev | hdf5-devel | hdf5-devel | hdf5-devel |
| chatgpt-devlibs | libnetcdf-dev | netcdf-devel | netcdf-devel | netcdf-devel |
| chatgpt-devlibs | libpq-dev | postgresql-devel | libpq-devel | libpq-devel |
| chatgpt-devlibs | libmariadb-dev | mariadb-connector-c-devel | mariadb-connector-c-devel | mariadb-connector-c-devel |
| chatgpt-devlibs | unixodbc-dev | unixODBC-devel | unixODBC-devel | unixODBC-devel |
| chatgpt-devlibs | libssl-dev | openssl-devel | openssl-devel | openssl-devel |
| chatgpt-devlibs | libxml2-dev | libxml2-devel | libxml2-devel | libxml2-devel |
| chatgpt-devlibs | libxslt1-dev | libxslt-devel | libxslt-devel | libxslt-devel |
| chatgpt-devlibs | libcurl4-openssl-dev | curl-devel | libcurl-devel | libcurl-devel |
| chatgpt-devlibs | libboost-dev | boost-devel | boost-devel | boost-devel |
| chatgpt-devlibs | libarmadillo-dev | - | armadillo-devel | armadillo-devel |
| chatgpt-devlibs | libspatialite-dev | - | libspatialite-devel | libspatialite-devel |
| chatgpt-devlibs | libkml-dev | libkml-devel | libkml-devel | libkml-devel |
| chatgpt-devlibs | libicu-dev | - | libicu-devel | libicu-devel |
| chatgpt-devlibs | libjpeg-dev | libjpeg-turbo-devel | libjpeg-turbo-devel | libjpeg-turbo-devel |
| chatgpt-devlibs | libpng-dev | libpng-devel | libpng-devel | libpng-devel |
| chatgpt-devlibs | libtiff-dev | libtiff-devel | libtiff-devel | libtiff-devel |
| chatgpt-devlibs | libwebp-dev | libwebp-devel | libwebp-devel | libwebp-devel |
| chatgpt-devlibs | libavif-dev | - | libavif-devel | libavif-devel |
| chatgpt-devlibs | libheif-dev | - | libheif-devel | libheif-devel |
| chatgpt-devlibs | libsqlite3-dev | sqlite-devel | sqlite-devel | sqlite-devel |
| chatgpt-devlibs | libzstd-dev | - | libzstd-devel | libzstd-devel |
| chatgpt-devlibs | liblz4-dev | lz4-devel | lz4-devel | lz4-devel |
| chatgpt-devlibs | libbz2-dev | bzip2-devel | bzip2-devel | bzip2-devel |
| chatgpt-devlibs | liblzma-dev | xz-devel | xz-devel | xz-devel |
| chatgpt-devlibs | zlib1g-dev | zlib-devel | zlib-devel | zlib-devel |
| chatgpt-devlibs | libx11-dev | libX11-devel | libX11-devel | libX11-devel |
| chatgpt-devlibs | libxt-dev | libXt-devel | libXt-devel | libXt-devel |
| chatgpt-devlibs | libcfitsio-dev | cfitsio-devel | cfitsio-devel | cfitsio-devel |
| chatgpt-devlibs | libfreexl-dev | freexl-devel | freexl-devel | freexl-devel |
| chatgpt-devlibs | libqhull-dev | qhull-devel | qhull-devel | qhull-devel |
| chatgpt-devlibs | libsuperlu-dev | SuperLU-devel | SuperLU-devel | SuperLU-devel |
| chatgpt-devlibs | libxerces-c-dev | xerces-c-devel | xerces-c-devel | xerces-c-devel |
| chatgpt-devlibs | liburiparser-dev | uriparser-devel | uriparser-devel | uriparser-devel |
| chatgpt-devlibs | librttopo-dev | - | librttopo-devel | librttopo-devel |
| chatgpt-devlibs | libblosc-dev | blosc-devel | blosc-devel | blosc-devel |
| chatgpt-devlibs | libgnutls28-dev | gnutls-devel | gnutls-devel | gnutls-devel |
| chatgpt-devlibs | libssh2-1-dev | libssh2-devel | libssh2-devel | libssh2-devel |
| chatgpt-devlibs | libkrb5-dev | krb5-devel | krb5-devel | krb5-devel |
| chatgpt-devlibs | libldap-dev | - | openldap-devel | openldap-devel |
| chatgpt-devlibs | libgmp-dev | gmp-devel | gmp-devel | gmp-devel |
| chatgpt-devlibs | libtirpc-dev | libtirpc-devel | libtirpc-devel | libtirpc-devel |
| chatgpt-devlibs | uuid-dev | - | libuuid-devel | libuuid-devel |
| chatgpt-devlibs | libxxhash-dev | xxhash-devel | xxhash-devel | xxhash-devel |
| chatgpt-devlibs | libdav1d-dev | - | libdav1d-devel | libdav1d-devel |
| chatgpt-devlibs | libaom-dev | - | libaom-devel | libaom-devel |
| chatgpt-devlibs | libgif-dev | giflib-devel | giflib-devel | giflib-devel |
| chatgpt-devlibs | libopenjp2-7-dev | openjpeg2-devel | openjpeg2-devel | openjpeg2-devel |
| chatgpt-devlibs | libexpat1-dev | expat-devel | expat-devel | expat-devel |
| chatgpt-devlibs | libarchive-dev | libarchive-devel | libarchive-devel | libarchive-devel |
| chatgpt-devlibs | libjson-c-dev | json-c-devel | json-c-devel | json-c-devel |
| chatgpt-devlibs | libltdl-dev | - | libtool-ltdl-devel | libtool-ltdl-devel |
| chatgpt-devlibs | libblas-dev | blas-devel openblas-devel | blas-devel openblas-devel | blas-devel openblas-devel |
| chatgpt-devlibs | liblapack-dev | lapack-devel | lapack-devel | lapack-devel |
| chatgpt-devlibs | libarpack2-dev | - | arpack-devel | arpack-devel |
| chatgpt-devlibs | libtesseract-dev | - | tesseract-devel | tesseract-devel |
| chatgpt-devlibs | libleptonica-dev | - | leptonica-devel | leptonica-devel |
| chatgpt-devlibs | libpoppler-dev | - | poppler-devel poppler-cpp-devel | poppler-devel poppler-cpp-devel |
| chatgpt-devlibs | libgraphviz-dev | graphviz-devel | graphviz-devel | graphviz-devel |
| chatgpt-langs | openjdk-21-jdk | msopenjdk-21 | java-21-openjdk-devel | java-21-openjdk-devel |
| chatgpt-langs | ant | ant | ant | ant |
| chatgpt-langs | ruby-full | ruby rubygems rubygem-rake | ruby ruby-devel rubygems rubygem-rake | ruby ruby-devel rubygems rubygem-rake |
| chatgpt-langs | php8.4-cli | php-cli php | php-cli php | php-cli php |
| chatgpt-langs | tcl | tcl | tcl | tcl |
| chatgpt-langs | tk | tk | tk | tk |
| chatgpt-server | nginx | nginx | nginx | nginx |
| chatgpt-server | apache2 | httpd | httpd | httpd |
| chatgpt-server | supervisor | - | supervisor | supervisor |
| chatgpt-server | firebird4.0-utils | - | firebird-utils firebird | firebird-utils firebird |
| chatgpt-desktop | xvfb | xorg-x11-server-Xvfb | xorg-x11-server-Xvfb | xorg-x11-server-Xvfb |
| chatgpt-desktop | x11vnc | - | x11vnc | x11vnc |
| chatgpt-desktop | websockify | - | python3-websockify | python3-websockify |
| chatgpt-desktop | openbox | - | openbox | openbox |
| chatgpt-desktop | picom | - | - | picom |
| chatgpt-desktop | scrot | - | - | scrot |
| chatgpt-desktop | wmctrl | - | wmctrl | wmctrl |
| chatgpt-desktop | x11-utils | xorg-x11-utils | xorg-x11-utils | xdpyinfo xwininfo xprop |
| chatgpt-desktop | xauth | xorg-x11-xauth | xorg-x11-xauth | xorg-x11-xauth |
| chatgpt-desktop | xdg-utils | xdg-utils | xdg-utils | xdg-utils |
| chatgpt-desktop | gnome-screenshot | - | gnome-screenshot | gnome-screenshot |
| chatgpt-desktop | inotify-tools | inotify-tools | inotify-tools | inotify-tools |
| chatgpt-desktop | xserver-xorg-video-dummy | - | xorg-x11-drv-dummy | xorg-x11-drv-dummy |
| chatgpt-desktop | dbus-x11 | - | dbus-x11 | dbus-x11 |
| chatgpt-fonts | fonts-croscore | - | google-arimo-fonts google-cousine-fonts google-tinos-fonts | google-arimo-fonts google-cousine-fonts google-tinos-fonts |
| chatgpt-fonts | fonts-crosextra-caladea | google-crosextra-caladea-fonts | google-crosextra-caladea-fonts | google-crosextra-caladea-fonts |
| chatgpt-fonts | fonts-crosextra-carlito | google-crosextra-carlito-fonts | google-carlito-fonts | google-carlito-fonts |
| chatgpt-fonts | fonts-dejavu | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts |
| chatgpt-fonts | fonts-lato | lato-fonts | lato-fonts | lato-fonts |
| chatgpt-fonts | fonts-liberation | - | liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts liberation-fonts | liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts liberation-fonts |
| chatgpt-fonts | fonts-liberation-sans-narrow | - | liberation-narrow-fonts | liberation-narrow-fonts |
| chatgpt-fonts | fonts-linuxlibertine | - | - | linux-libertine-fonts linux-libertine-biolinum-fonts |
| chatgpt-fonts | fonts-noto | - | google-noto-sans-fonts google-noto-serif-fonts google-noto-sans-mono-fonts | google-noto-sans-fonts google-noto-serif-fonts google-noto-sans-mono-fonts |
| chatgpt-fonts | fonts-noto-cjk | google-noto-sans-cjk-ttc-fonts google-noto-serif-cjk-ttc-fonts | google-noto-sans-cjk-ttc-fonts google-noto-serif-cjk-ttc-fonts | - |
| chatgpt-fonts | fonts-noto-color-emoji | google-noto-emoji-color-fonts | google-noto-emoji-color-fonts | google-noto-color-emoji-fonts |
| chatgpt-fonts | fonts-opensymbol | - | libreoffice-opensymbol-fonts | libreoffice-opensymbol-fonts |
| chatgpt-fonts | fonts-sil-gentium | - | - | sil-gentium-fonts sil-gentium-basic-fonts |
| chatgpt-fonts | fonts-urw-base35 | - | urw-base35-fonts | urw-base35-fonts |
