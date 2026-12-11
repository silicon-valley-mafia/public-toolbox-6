# deb -> rpm mapping (public-toolbox-4 debs -> public-toolbox-5 rpms)

Target: **Azure Linux 3.0** (x86_64, glibc 2.38). Source rule: Azure Linux 3.0 first, then Fedora 39 (same glibc 2.38; also gives one consistent TeX Live 2023), then AlmaLinux 9 + EPEL.

162 deb packages: 96 from Azure Linux 3.0, 62 from Fedora 39, 0 from AlmaLinux 9, 4 without any RPM (libreoffice-report-builder, libreoffice-script-provider-bsh, libreoffice-script-provider-js, libreoffice-sdbc-firebird).

| set | deb (toolbox-4) | rpm name(s) | source | note |
|---|---|---|---|---|
| chatgpt-office | libreoffice | libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-draw | Fedora 39 |  |
| chatgpt-office | libreoffice-base | libreoffice-base | Fedora 39 |  |
| chatgpt-office | libreoffice-math | libreoffice-math | Fedora 39 |  |
| chatgpt-office | libreoffice-gtk3 | libreoffice-gtk3 | Fedora 39 |  |
| chatgpt-office | libreoffice-nlpsolver | libreoffice-nlpsolver | Fedora 39 |  |
| chatgpt-office | libreoffice-report-builder | - | NONE |  |
| chatgpt-office | libreoffice-script-provider-bsh | - | NONE |  |
| chatgpt-office | libreoffice-script-provider-js | - | NONE |  |
| chatgpt-office | libreoffice-script-provider-python | libreoffice-pyuno | Fedora 39 |  |
| chatgpt-office | libreoffice-sdbc-firebird | - | NONE |  |
| chatgpt-office | libreoffice-sdbc-postgresql | libreoffice-postgresql | Fedora 39 |  |
| chatgpt-office | libreoffice-wiki-publisher | libreoffice-wiki-publisher | Fedora 39 |  |
| chatgpt-office | pandoc | pandoc | Fedora 39 |  |
| chatgpt-office | antiword | antiword | Fedora 39 |  |
| chatgpt-office | unrtf | unrtf | Fedora 39 |  |
| chatgpt-office | xmlstarlet | xmlstarlet | Azure Linux 3.0 |  |
| chatgpt-office | tesseract-ocr | tesseract tesseract-langpack-eng tesseract-osd | Fedora 39 |  |
| chatgpt-office | graphviz | graphviz | Azure Linux 3.0 |  |
| chatgpt-office | hunspell-en-us | hunspell-en-US hunspell-en | Azure Linux 3.0 |  |
| chatgpt-ocrlangs | tesseract-ocr-all | tesseract-langpack-deu tesseract-langpack-fra tesseract-langpack-spa tesseract-langpack-ita tesseract-langpack-por tesseract-langpack-rus tesseract-langpack-chi_sim tesseract-langpack-chi_tra tesseract-langpack-jpn tesseract-langpack-kor tesseract-langpack-ara tesseract-langpack-hin tesseract-langpack-tam tesseract-langpack-tel tesseract-langpack-kan tesseract-langpack-mal tesseract-langpack-ben tesseract-langpack-guj tesseract-langpack-mar tesseract-langpack-pan | Fedora 39 |  |
| chatgpt-browser | chromium | chromium chromium-headless | Fedora 39 |  |
| chatgpt-media | ffmpeg | ffmpeg-free | Fedora 39 |  |
| chatgpt-media | sox | sox | Azure Linux 3.0 |  |
| chatgpt-media | lame | lame | Azure Linux 3.0 |  |
| chatgpt-media | flac | flac | Azure Linux 3.0 |  |
| chatgpt-media | espeak | espeak-ng | Azure Linux 3.0 |  |
| chatgpt-media | gstreamer1.0-plugins-good | gstreamer1-plugins-good | Fedora 39 |  |
| chatgpt-media | gstreamer1.0-plugins-bad | gstreamer1-plugins-bad-free | Fedora 39 |  |
| chatgpt-media | gstreamer1.0-plugins-ugly | gstreamer1-plugins-ugly-free | Fedora 39 |  |
| chatgpt-media | gstreamer1.0-libav | gstreamer1-plugin-libav | Fedora 39 |  |
| chatgpt-media | timgm6mb-soundfont | fluid-soundfont-gm | Fedora 39 | alternative: fluid-soundfont-gm (General MIDI soundfont, same role) |
| chatgpt-media | python3-pyaudio | python3-pyaudio | Fedora 39 |  |
| chatgpt-media | libportaudio2 | portaudio | Fedora 39 |  |
| chatgpt-cad | openscad | openscad | Fedora 39 |  |
| chatgpt-cad | openscad-mcad | openscad-MCAD | Fedora 39 |  |
| chatgpt-dev | build-essential | gcc gcc-c++ make glibc-devel kernel-headers binutils | Azure Linux 3.0 |  |
| chatgpt-dev | gfortran | gcc-gfortran | Fedora 39 |  |
| chatgpt-dev | cmake | cmake | Azure Linux 3.0 |  |
| chatgpt-dev | ninja-build | ninja-build | Azure Linux 3.0 |  |
| chatgpt-dev | autoconf | autoconf | Azure Linux 3.0 |  |
| chatgpt-dev | automake | automake | Azure Linux 3.0 |  |
| chatgpt-dev | libtool | libtool | Azure Linux 3.0 |  |
| chatgpt-dev | swig | swig | Azure Linux 3.0 |  |
| chatgpt-dev | pkgconf | pkgconf pkgconf-pkg-config | Azure Linux 3.0 |  |
| chatgpt-dev | m4 | m4 | Azure Linux 3.0 |  |
| chatgpt-dev | patch | patch | Azure Linux 3.0 |  |
| chatgpt-dev | pahole | dwarves | Azure Linux 3.0 |  |
| chatgpt-dev | git | git | Azure Linux 3.0 |  |
| chatgpt-dev | jq | jq | Azure Linux 3.0 |  |
| chatgpt-dev | ripgrep | ripgrep | Azure Linux 3.0 |  |
| chatgpt-dev | rsync | rsync | Azure Linux 3.0 |  |
| chatgpt-dev | zip | zip | Azure Linux 3.0 |  |
| chatgpt-dev | unzip | unzip | Azure Linux 3.0 |  |
| chatgpt-dev | zstd | zstd | Azure Linux 3.0 |  |
| chatgpt-dev | socat | socat | Azure Linux 3.0 |  |
| chatgpt-dev | netcat-openbsd | nmap-ncat | Azure Linux 3.0 |  |
| chatgpt-dev | vim | vim | Azure Linux 3.0 |  |
| chatgpt-dev | python3-dev | python3-devel | Azure Linux 3.0 |  |
| chatgpt-dev | python3-tk | python3-tkinter | Fedora 39 |  |
| chatgpt-dev | pipx | pipx | Fedora 39 |  |
| chatgpt-devlibs | libgdal-dev | gdal-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libgeos-dev | geos-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libproj-dev | proj-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | proj-bin | proj | Azure Linux 3.0 |  |
| chatgpt-devlibs | gdal-bin | gdal | Azure Linux 3.0 |  |
| chatgpt-devlibs | libhdf5-dev | hdf5-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libnetcdf-dev | netcdf-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libpq-dev | postgresql-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libmariadb-dev | mariadb-connector-c-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | unixodbc-dev | unixODBC-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libssl-dev | openssl-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libxml2-dev | libxml2-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libxslt1-dev | libxslt-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libcurl4-openssl-dev | curl-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libboost-dev | boost-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libarmadillo-dev | armadillo-devel | Fedora 39 |  |
| chatgpt-devlibs | libspatialite-dev | libspatialite-devel | Fedora 39 |  |
| chatgpt-devlibs | libkml-dev | libkml-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libicu-dev | libicu-devel | Fedora 39 |  |
| chatgpt-devlibs | libjpeg-dev | libjpeg-turbo-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libpng-dev | libpng-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libtiff-dev | libtiff-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libwebp-dev | libwebp-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libavif-dev | libavif-devel | Fedora 39 |  |
| chatgpt-devlibs | libheif-dev | libheif-devel | Fedora 39 |  |
| chatgpt-devlibs | libsqlite3-dev | sqlite-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libzstd-dev | libzstd-devel | Fedora 39 |  |
| chatgpt-devlibs | liblz4-dev | lz4-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libbz2-dev | bzip2-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | liblzma-dev | xz-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | zlib1g-dev | zlib-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libx11-dev | libX11-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libxt-dev | libXt-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libcfitsio-dev | cfitsio-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libfreexl-dev | freexl-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libqhull-dev | qhull-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libsuperlu-dev | SuperLU-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libxerces-c-dev | xerces-c-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | liburiparser-dev | uriparser-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | librttopo-dev | librttopo-devel | Fedora 39 |  |
| chatgpt-devlibs | libblosc-dev | blosc-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libgnutls28-dev | gnutls-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libssh2-1-dev | libssh2-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libkrb5-dev | krb5-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libldap-dev | openldap-devel | Fedora 39 |  |
| chatgpt-devlibs | libgmp-dev | gmp-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libtirpc-dev | libtirpc-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | uuid-dev | libuuid-devel | Fedora 39 |  |
| chatgpt-devlibs | libxxhash-dev | xxhash-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libdav1d-dev | libdav1d-devel | Fedora 39 |  |
| chatgpt-devlibs | libaom-dev | libaom-devel | Fedora 39 |  |
| chatgpt-devlibs | libgif-dev | giflib-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libopenjp2-7-dev | openjpeg2-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libexpat1-dev | expat-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libarchive-dev | libarchive-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libjson-c-dev | json-c-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libltdl-dev | libtool-ltdl-devel | Fedora 39 |  |
| chatgpt-devlibs | libblas-dev | blas-devel openblas-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | liblapack-dev | lapack-devel | Azure Linux 3.0 |  |
| chatgpt-devlibs | libarpack2-dev | arpack-devel | Fedora 39 |  |
| chatgpt-devlibs | libtesseract-dev | tesseract-devel | Fedora 39 |  |
| chatgpt-devlibs | libleptonica-dev | leptonica-devel | Fedora 39 |  |
| chatgpt-devlibs | libpoppler-dev | poppler-devel poppler-cpp-devel | Fedora 39 |  |
| chatgpt-devlibs | libgraphviz-dev | graphviz-devel | Azure Linux 3.0 |  |
| chatgpt-langs | openjdk-21-jdk | msopenjdk-21 | Azure Linux 3.0 |  |
| chatgpt-langs | ant | ant | Azure Linux 3.0 |  |
| chatgpt-langs | ruby-full | ruby rubygems rubygem-rake | Azure Linux 3.0 |  |
| chatgpt-langs | php8.4-cli | php-cli php | Azure Linux 3.0 |  |
| chatgpt-langs | tcl | tcl | Azure Linux 3.0 |  |
| chatgpt-langs | tk | tk | Azure Linux 3.0 |  |
| chatgpt-server | nginx | nginx | Azure Linux 3.0 |  |
| chatgpt-server | apache2 | httpd | Azure Linux 3.0 |  |
| chatgpt-server | supervisor | supervisor | Fedora 39 |  |
| chatgpt-server | firebird4.0-utils | firebird-utils firebird | Fedora 39 |  |
| chatgpt-desktop | xvfb | xorg-x11-server-Xvfb | Azure Linux 3.0 |  |
| chatgpt-desktop | x11vnc | x11vnc | Fedora 39 |  |
| chatgpt-desktop | websockify | python3-websockify | Fedora 39 |  |
| chatgpt-desktop | openbox | openbox | Fedora 39 |  |
| chatgpt-desktop | picom | picom | Fedora 39 |  |
| chatgpt-desktop | scrot | scrot | Fedora 39 |  |
| chatgpt-desktop | wmctrl | wmctrl | Fedora 39 |  |
| chatgpt-desktop | x11-utils | xorg-x11-utils | Azure Linux 3.0 |  |
| chatgpt-desktop | xauth | xorg-x11-xauth | Azure Linux 3.0 |  |
| chatgpt-desktop | xdg-utils | xdg-utils | Azure Linux 3.0 |  |
| chatgpt-desktop | gnome-screenshot | gnome-screenshot | Fedora 39 |  |
| chatgpt-desktop | inotify-tools | inotify-tools | Azure Linux 3.0 |  |
| chatgpt-desktop | xserver-xorg-video-dummy | xorg-x11-drv-dummy | Fedora 39 |  |
| chatgpt-desktop | dbus-x11 | dbus-x11 | Fedora 39 |  |
| chatgpt-fonts | fonts-croscore | google-arimo-fonts google-cousine-fonts google-tinos-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-crosextra-caladea | google-crosextra-caladea-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-crosextra-carlito | google-crosextra-carlito-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-dejavu | dejavu-sans-fonts dejavu-serif-fonts dejavu-sans-mono-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-lato | lato-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-liberation | liberation-sans-fonts liberation-serif-fonts liberation-mono-fonts liberation-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-liberation-sans-narrow | liberation-narrow-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-linuxlibertine | linux-libertine-fonts linux-libertine-biolinum-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-noto | google-noto-sans-fonts google-noto-serif-fonts google-noto-sans-mono-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-noto-cjk | google-noto-sans-cjk-ttc-fonts google-noto-serif-cjk-ttc-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-noto-color-emoji | google-noto-emoji-color-fonts | Azure Linux 3.0 |  |
| chatgpt-fonts | fonts-opensymbol | libreoffice-opensymbol-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-sil-gentium | sil-gentium-fonts sil-gentium-basic-fonts | Fedora 39 |  |
| chatgpt-fonts | fonts-urw-base35 | urw-base35-fonts | Fedora 39 |  |
