#!/usr/bin/env python3
"""Unpack RPM packages and run them WITHOUT root, rpm -i, dnf or tdnf.

Usage:  python3 unpack_rpms.py RPM_DIR PREFIX
        python3 unpack_rpms.py --fix PREFIX     # redo the fixes + wrappers only (e.g. after adding a sibling prefix)
        export PATH="PREFIX/bin:$PATH"      # then: iverilog, vvp, dot, soffice, ...

Use ONE PREFIX PER SOURCE DISTRO (e.g. ~/tbx/azl3 and ~/tbx/f39): each program then only sees libraries built for
it. Fonts are shared: every prefix's fonts.conf lists the fonts of all sibling prefixes (marked by .tbx-prefix).

- Pure Python RPM + cpio reader (gzip / bzip2 / xz / zstd payloads). zstd needs Python 3.14+, the zstandard
  module, a bundled tools/wheels/zstandard-*-cpXY-*.whl (no pip needed), or falls back to rpm2cpio / bsdtar.
- Package scripts (%post ...) are NOT run; the steps that matter for running in place are done here:
  absolute symlinks re-pointed into PREFIX, LibreOffice rc files, fontconfig dirs, GNU ld scripts (libc.so ...).
- PREFIX/bin gets one small wrapper per program in PREFIX/usr/bin and usr/sbin (nginx, httpd ...), plus java/javac/...
  of the newest JDK in usr/lib/jvm and Chromium's real binary (LD_LIBRARY_PATH only for that program, plus the paths
  Icarus Verilog / Graphviz / pandoc / fontconfig / tesseract / espeak-ng need).
- Run it again with another RPM_DIR and the same PREFIX to add more packages.
- Split files (<name>.rpm.part01, .part02 ... from the < 100 MB rule) are joined in memory automatically.
"""
import bz2, gzip, io, lzma, os, pathlib, shutil, stat, struct, subprocess, sys

LIB = "usr/lib64"


# ---------- RPM container ----------
def _header(data, off):
    if data[off:off + 3] != b"\x8e\xad\xe8":
        raise ValueError("bad RPM header magic")
    n, size = struct.unpack(">II", data[off + 8:off + 16])
    idx = off + 16
    store = idx + 16 * n
    tags = {}
    for i in range(n):
        tag, typ, o, cnt = struct.unpack(">IIII", data[idx + 16 * i:idx + 16 * i + 16])
        tags[tag] = (typ, store + o, cnt)
    return tags, store + size


def _string(data, entry):
    _, o, _ = entry
    return data[o:data.index(b"\0", o)].decode()


def rpm_payload(data, name):
    if data[:4] != b"\xed\xab\xee\xdb":
        raise ValueError(f"{name}: not an RPM")
    _, end = _header(data, 96)                       # signature header
    end += (8 - end % 8) % 8
    tags, end = _header(data, end)                   # main header
    comp = _string(data, tags[1125]) if 1125 in tags else "gzip"   # RPMTAG_PAYLOADCOMPRESSOR
    return comp, data[end:]


def _zstd(raw):
    try:
        from compression import zstd  # Python 3.14+
        return zstd.decompress(raw)
    except ImportError:
        pass
    try:
        import zstandard
    except ImportError:
        zstandard = None
        tag = f"cp{sys.version_info.major}{sys.version_info.minor}"
        for w in sorted((pathlib.Path(__file__).resolve().parent / "wheels").glob(f"zstandard-*-{tag}-*.whl")):
            import tempfile, zipfile
            d = tempfile.mkdtemp(prefix="zstd-wheel-")
            zipfile.ZipFile(w).extractall(d)
            sys.path.insert(0, d)
            import zstandard
            break
    if zstandard is not None:
        return zstandard.ZstdDecompressor().stream_reader(io.BytesIO(raw)).read()
    exe = shutil.which("zstd") or shutil.which("unzstd")
    if exe:
        return subprocess.run([exe, "-dc"], input=raw, capture_output=True, check=True).stdout
    return None


def decompress(comp, raw, what):
    if comp in ("gzip", ""):
        return gzip.decompress(raw)
    if comp == "bzip2":
        return bz2.decompress(raw)
    if comp in ("xz", "lzma"):
        return lzma.decompress(raw)
    if comp == "zstd":
        return _zstd(raw)
    raise ValueError(f"{what}: unknown payload compressor {comp}")


def cpio_extract(buf, prefix):
    """newc / crc cpio ('070701' / '070702'); hard links: data comes with the last link."""
    i, links = 0, {}
    while i + 110 <= len(buf):
        magic = buf[i:i + 6]
        if magic not in (b"070701", b"070702"):
            raise ValueError(f"bad cpio magic {magic!r} at {i}")
        f = [int(buf[i + 6 + 8 * k:i + 14 + 8 * k], 16) for k in range(13)]
        ino, mode, nlink, size, namesize = f[0], f[1], f[4], f[6], f[11]
        name = buf[i + 110:i + 110 + namesize - 1].decode("utf-8", "surrogateescape")
        i = (i + 110 + namesize + 3) & ~3
        body = buf[i:i + size]
        i = (i + size + 3) & ~3
        if name == "TRAILER!!!":
            break
        rel = name[2:] if name.startswith("./") else name.lstrip("/")
        if not rel or rel == ".":
            continue
        p = prefix / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if stat.S_ISDIR(mode):
            if p.is_symlink():
                continue  # keep a link made by an earlier package
            p.mkdir(exist_ok=True)
            os.chmod(p, (mode & 0o7777) | 0o700)
        elif stat.S_ISLNK(mode):
            if p.is_symlink() or p.is_file():
                p.unlink()
            elif p.is_dir():
                continue
            p.symlink_to(bytes(body).decode("utf-8", "surrogateescape"))
        elif stat.S_ISREG(mode):
            if nlink > 1 and size == 0:
                links.setdefault(ino, []).append(p)
                continue
            if p.is_symlink() or p.exists():
                p.unlink()
            p.write_bytes(body)
            os.chmod(p, (mode & 0o7777 & ~0o6000) | 0o600)
            for q in links.pop(ino, []):
                if q.is_symlink() or q.exists():
                    q.unlink()
                shutil.copy2(p, q)
        # device nodes / fifos are skipped (never needed to run a program)


def read_rpm(path):
    """Bytes of an .rpm, or of a split .rpm (.part01, .part02 ...) joined in order."""
    if path.name.endswith(".part01"):
        base = path.name[:-len(".part01")]
        return base, b"".join(p.read_bytes() for p in sorted(path.parent.glob(base + ".part[0-9][0-9]")))
    return path.name, path.read_bytes()


def extract(path, prefix):
    name, data = read_rpm(path)
    comp, raw = rpm_payload(data, name)
    buf = decompress(comp, raw, name)
    if buf is None:  # no zstd in Python: let the system tools decompress
        if shutil.which("rpm2cpio"):
            buf = subprocess.run(["rpm2cpio", "-"], input=data, capture_output=True, check=True).stdout
        elif shutil.which("bsdtar"):
            subprocess.run(["bsdtar", "-xf", "-", "-C", str(prefix)], input=data, check=True)
            return
        else:
            raise SystemExit(f"{name}: zstd payload - needs Python 3.14+, the zstandard module, "
                             f"tools/wheels/zstandard-*-cp{sys.version_info.major}{sys.version_info.minor}-*.whl, "
                             "zstd, rpm2cpio or bsdtar")
    cpio_extract(bytes(buf), prefix)


# ---------- making the unpacked tree runnable ----------
def fix_links(prefix):
    for root, dirs, files in os.walk(prefix):
        for n in dirs + files:
            p = pathlib.Path(root) / n
            if p.is_symlink():
                target = os.readlink(p)
                if target.startswith("/"):
                    inside = prefix / target.lstrip("/")
                    p.unlink()
                    p.symlink_to(os.path.relpath(inside, p.parent))


def fix_libreoffice_rc(prefix):
    """LibreOffice rc files hard-code file:///usr/lib64/libreoffice (and /etc paths): re-point them into PREFIX,
    else UNO throws DeploymentException / NoSuchElementException."""
    url = "file://" + str(prefix.resolve())
    for p in list((prefix / LIB / "libreoffice/program").glob("*rc")) + list((prefix / "etc/libreoffice").glob("*rc")):
        if p.is_symlink() or not p.is_file():
            continue
        text = p.read_text(errors="surrogateescape")
        new = text.replace("file:///usr/", url + "/usr/").replace("file:///etc/", url + "/etc/")
        if new != text:
            p.write_text(new, errors="surrogateescape")


def lib_dirs(prefix):
    """LibreOffice's program dir FIRST (UNO finds unorc next to libuno_*), then usr/lib64, lib64, usr/lib and
    every first-level subfolder of usr/lib64 holding lib*.so* files."""
    base = [prefix / LIB / "libreoffice/program", prefix / LIB, prefix / "lib64", prefix / "usr/lib"]
    arch = prefix / LIB
    extra = sorted({p.parent for p in arch.glob("*/lib*.so*")}) if arch.is_dir() else []
    return ":".join(str(d) for d in base + [d for d in extra if d not in base])


def prefer_host_libs(prefix, libs):
    """A BUNDLED library that needs a newer glibc than this host has is moved to PREFIX/aside/ when the host has
    its own copy (same soname). Repeats until ldd is clean or nothing more can be moved."""
    import re
    elves = [p for d in ("usr/bin", LIB) for p in (prefix / d).rglob("*")
             if p.is_file() and not p.is_symlink() and p.read_bytes()[:4] == b"\x7fELF"]
    host_dirs = [pathlib.Path(d) for d in ("/lib64", "/usr/lib64", "/lib/x86_64-linux-gnu", "/usr/lib/x86_64-linux-gnu")]
    moved = []
    for _ in range(6):
        bad = set()
        for e in elves:
            try:
                r = subprocess.run(["ldd", str(e)], capture_output=True, text=True,
                                   env={**os.environ, "LD_LIBRARY_PATH": libs}, timeout=30)
            except (OSError, subprocess.TimeoutExpired):
                return moved
            for m in re.finditer(r"version `[^']+' not found \(required by (\S+)\)", r.stdout + r.stderr):
                p = pathlib.Path(m.group(1))
                if str(p).startswith(str(prefix)) and p.parent != prefix / "usr/bin" and ".so" in p.name:
                    bad.add(p)
        progress = False
        for p in bad:
            soname = p.name.split(".so")[0] + ".so." + p.name.split(".so.")[1].split(".")[0] if ".so." in p.name else p.name
            if not any((h / soname).exists() for h in host_dirs):
                continue
            aside = prefix / "aside"
            aside.mkdir(exist_ok=True)
            for q in list(p.parent.glob(soname + "*")):
                shutil.move(str(q), str(aside / q.name))
            moved.append(soname)
            progress = True
        elves = [e for e in elves if e.exists()]
        if not progress:
            break
    return moved


def layout(prefix, rpms):
    """Azure Linux keeps 64-bit libraries in /usr/lib (its filesystem package links /usr/lib64, /lib64 and /lib
    to it). Recreate those links in a prefix of Azure Linux packages so /usr/lib64/... paths work there too."""
    if not any(".azl" in r.name for r in rpms):
        return
    (prefix / "usr/lib").mkdir(parents=True, exist_ok=True)
    for link, target in (("usr/lib64", "lib"), ("lib64", "usr/lib"), ("lib", "usr/lib")):
        p = prefix / link
        if not p.exists() and not p.is_symlink():
            p.symlink_to(target)


def fix_ld_scripts(prefix):
    """libc.so, libm.so ... are GNU ld text scripts naming absolute paths (/usr/lib64/libc_nonshared.a): point each
    path that exists inside PREFIX there; missing ones (e.g. the loader) keep the host path."""
    import re
    seen = set()
    for d in (prefix / LIB, prefix / "lib64", prefix / "usr/lib"):
        if not d.is_dir() or d.resolve() in seen:
            continue
        seen.add(d.resolve())
        for p in d.glob("*.so"):
            if p.is_symlink() or not p.is_file() or p.stat().st_size > 4096:
                continue
            head = p.read_bytes()[:4096]
            if b"GNU ld script" not in head and b"GROUP" not in head and b"INPUT" not in head:
                continue
            text = head.decode("utf-8", "surrogateescape")
            def repl(m):
                path = m.group(0)
                return str(prefix) + path if (prefix / path.lstrip("/")).exists() else path
            new = re.sub(r"(?<![\w./-])/(?:usr/)?lib(?:64|32)?/[\w./+-]+", repl, text)
            if new != text:
                p.write_text(new, errors="surrogateescape")


def make_libc_script(prefix):
    """Azure Linux ships the libc.so ld script in glibc itself (never bundled), glibc-devel only brings
    libc_nonshared.a: then ld found the HOST /usr/lib/libc.so, which names a /usr/lib/libc_nonshared.a the host does
    not have. Write a libc.so next to the prefix's libc_nonshared.a: host libc.so.6 + loader, prefix nonshared."""
    for d in (prefix / LIB, prefix / "usr/lib"):
        a = d / "libc_nonshared.a"
        if not a.is_file() or (d / "libc.so").exists():
            continue
        libc = next((p for p in ("/lib64/libc.so.6", "/usr/lib64/libc.so.6", "/lib/x86_64-linux-gnu/libc.so.6",
                                 "/usr/lib/x86_64-linux-gnu/libc.so.6", "/usr/lib/libc.so.6") if os.path.exists(p)), None)
        ld = next((p for p in ("/lib64/ld-linux-x86-64.so.2", "/usr/lib64/ld-linux-x86-64.so.2",
                               "/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2") if os.path.exists(p)), None)
        if not libc or not ld:
            return
        (d / "libc.so").write_text("/* GNU ld script (written by tools/unpack_rpms.py) */\nOUTPUT_FORMAT(elf64-x86-64)\n"
                                   "GROUP ( %s %s AS_NEEDED ( %s ) )\n" % (libc, a.resolve(), ld))
        return


def prefixes(prefix):
    """PREFIX first, then its sibling prefixes (folders next to it holding a .tbx-prefix marker)."""
    sibs = sorted(p for p in prefix.parent.iterdir() if p != prefix and (p / ".tbx-prefix").exists())
    return [prefix] + sibs


def fix_fontconfig(prefix):
    """etc/fonts/fonts.conf lists the HOST font dirs and a relative conf.d include: add the font dirs of this and
    every sibling prefix (rebuilt on every run) and make the include absolute."""
    import re
    fc = prefix / "etc/fonts/fonts.conf"
    if not fc.is_file() or fc.is_symlink():
        return False
    text = fc.read_text(errors="surrogateescape")
    new = re.sub(r"\s*<!-- tbx -->.*?<!-- /tbx -->", "", text, flags=re.S)
    dirs = "".join(f"\n\t<dir>{p}/usr/share/fonts</dir>" for p in prefixes(prefix) if (p / "usr/share/fonts").is_dir())
    block = f"\n\t<!-- tbx -->{dirs}\n\t<!-- /tbx -->"
    anchor = "<dir>/usr/share/fonts</dir>"
    new = new.replace(anchor, anchor + block, 1) if anchor in new else new.replace("</fontconfig>", block + "\n</fontconfig>", 1)
    new = new.replace('<include ignore_missing="yes">conf.d</include>',
                      f'<include ignore_missing="yes">{prefix}/etc/fonts/conf.d</include>')
    if new != text:
        fc.write_text(new, errors="surrogateescape")
    return new != text


def interpreter(prefix, exe):
    """'#!/usr/bin/perl -w' or '#!/usr/bin/env python3' -> (prefix wrapper of that interpreter, its args) when
    the prefix has that interpreter (the host may not have it at all, e.g. perl on Azure Linux core)."""
    try:
        with open(exe, "rb") as f:
            head = f.read(256)
    except OSError:
        return None
    if not head.startswith(b"#!"):
        return None
    words = head[2:].split(b"\n", 1)[0].decode("utf-8", "replace").split()
    if not words:
        return None
    if pathlib.PurePath(words[0]).name == "env":
        words = [w for w in words[1:] if not w.startswith("-")][:1]
        if not words:
            return None
    name = pathlib.PurePath(words[0]).name
    if name in ("sh", "bash", "dash") or not (prefix / "usr/bin" / name).exists():
        return None
    return name, " ".join(words[1:2])


def perl_lib(prefix):
    dirs = [prefix / d for d in ("usr/local/share/perl5", "usr/local/lib64/perl5", "usr/share/perl5/vendor_perl",
                                  "usr/lib64/perl5/vendor_perl", "usr/share/perl5", "usr/lib64/perl5")]
    return ":".join(str(d) for d in dirs if d.is_dir())


def env_extra(prefix):
    """Run-time paths some programs compile in absolutely: ImageMagick modules/config, pandoc's data dir."""
    env = {}
    for lib in (prefix / LIB, prefix / "usr/lib"):
        for m in sorted(lib.glob("ImageMagick-*/modules-*")):
            if (m / "coders").is_dir():
                env["MAGICK_CODER_MODULE_PATH"] = str(m / "coders")
            if (m / "filters").is_dir():
                env["MAGICK_FILTER_MODULE_PATH"] = str(m / "filters")
    conf = [p for p in sorted(list((prefix / LIB).glob("ImageMagick-*/config-*")) + list((prefix / "etc").glob("ImageMagick-*"))
                              + list((prefix / "usr/share").glob("ImageMagick-*"))) if p.is_dir()]
    if conf:
        env["MAGICK_CONFIGURE_PATH"] = ":".join(dict.fromkeys(str(p) for p in conf))
    for lib in (prefix / LIB, prefix / "usr/lib"):
        q = lib / "qt5/plugins"
        if q.is_dir() and "QT_PLUGIN_PATH" not in env:  # Qt finds its platform plugins (offscreen, xcb) in the prefix
            env["QT_PLUGIN_PATH"] = str(q)
            env["QT_QPA_PLATFORM_PLUGIN_PATH"] = str(q / "platforms")
    data = sorted((prefix / "usr/share").glob("pandoc*/data/abbreviations"))
    env["pandoc_datadir"] = str(data[0].parent.parent if data else prefix / "usr/share/pandoc")
    td = sorted((prefix / "usr/share").glob("tesseract*/tessdata"))
    if td:  # tesseract looks in /usr/share/tesseract/tessdata (compiled in)
        env["TESSDATA_PREFIX"] = str(td[0])
    if (prefix / "usr/share/espeak-ng-data").is_dir():  # espeak-ng: folder that holds espeak-ng-data/
        env["ESPEAK_DATA_PATH"] = str(prefix / "usr/share")
    fb = prefix / LIB / "flexiblas"  # FlexiBLAS reads /etc/flexiblasrc + /usr/lib64/flexiblas (absolute) -> abort
    backs = sorted(fb.glob("libflexiblas_*.so"), key=lambda p: ("openblas-openmp" not in p.name, "openblas" not in p.name, p.name))
    if backs:
        env["FLEXIBLAS_LIBRARY_PATH"] = str(fb)
        env["FLEXIBLAS"] = str(backs[0])
    return env


def cc_flags(prefix, name):
    """gcc / g++ from the prefix: find crt*.o, libc.so and the C / C++ headers inside the prefix."""
    import re
    inc, lib = prefix / "usr/include", prefix / LIB
    if not re.fullmatch(r"(?:[\w.-]+-)?(?:gcc|g\+\+|cc|c\+\+)(?:-[\d.]+)?", name) or not (inc / "stdio.h").exists():
        return ""
    dirs = []
    if "++" in name:
        for v in sorted((inc / "c++").glob("*")):
            dirs += [v, *sorted(v.glob("x86_64-*")), v / "backward"]
    dirs = [d for d in dirs if d.is_dir()] + [inc]
    return f'-B "{lib}/" ' + " ".join(f'-isystem "{d}"' for d in dirs) + f' -L "{lib}"'


def pdftk_run(prefix):
    """Fedora's pdftk script sources /usr/share/java-utils/java-functions (absolute): call java directly instead."""
    import re
    jars = {}
    for j in sorted((prefix / "usr/share/java").rglob("*.jar")):
        for k in ("pdftk", "bcprov", "commons-lang3"):
            if j.name.startswith(k):
                jars.setdefault(k, j)
    javas = sorted((prefix / "usr/lib/jvm").glob("*/bin/java"),
                   key=lambda p: int((re.findall(r"\d+", p.parent.parent.name) or [0])[0]))
    if "pdftk" not in jars or not javas:
        return None
    return f'exec "{javas[-1]}" -cp "{":".join(str(v) for v in jars.values())}" com.gitlab.pdftk_java.pdftk "$@"\n'


def wrappers(prefix):
    bindir = prefix / "bin"
    bindir.mkdir(exist_ok=True)
    libs = lib_dirs(prefix)
    plib = perl_lib(prefix)
    envx = "".join(f'export {k}="{v}"\n' for k, v in env_extra(prefix).items())
    ivl = prefix / LIB / "ivl"
    gv = prefix / LIB / "graphviz"
    fc = prefix / "etc/fonts/fonts.conf"
    made = []
    exes = [e for d in ("usr/bin", "usr/sbin") for e in sorted((prefix / d).glob("*"))]
    import re
    javas = sorted((prefix / "usr/lib/jvm").glob("*/bin/java"),
                   key=lambda p: int((re.findall(r"\d+", p.parent.parent.name) or [0])[0]))
    if javas and not (prefix / "usr/bin/java").exists():  # java/javac/jar ... normally linked by alternatives (not run)
        exes += sorted(javas[-1].parent.glob("*"))
    chrome = prefix / LIB / "chromium-browser"
    exes += [chrome / "headless_shell"]  # skipped below when missing
    seen = set()
    for exe in exes:
        if exe.name in seen or not (exe.is_file() and os.access(exe, os.X_OK)):
            continue
        seen.add(exe.name)
        extra = {"iverilog": f'-B "{ivl}"', "vvp": f'-M "{ivl}"'}.get(exe.name, "") or cc_flags(prefix, exe.name)
        interp = interpreter(prefix, exe)
        run = (f'exec "{bindir / interp[0]}" {interp[1]} "{exe}" {extra} "$@"\n' if interp
               else f'exec "{exe}" {extra} "$@"\n')
        if exe.name == "pdftk":
            run = pdftk_run(prefix) or run
        if exe.name in ("chromium-browser", "chromium") and (chrome / "chromium-browser").is_file():
            run = f'exec "{chrome / "chromium-browser"}" "$@"\n'  # Fedora's launcher script hard-codes /usr/lib64
        w = bindir / exe.name
        w.write_text("#!/bin/sh\n"
                     f'export LD_LIBRARY_PATH="{libs}${{LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}}"\n'
                     f'export GVBINDIR="{gv}"\n'
                     + envx
                     + (f'export FONTCONFIG_FILE="${{FONTCONFIG_FILE:-{fc}}}"\n' if fc.is_file() else "")
                     + (f'export PERL5LIB="{plib}${{PERL5LIB:+:$PERL5LIB}}"\n' if plib else "")
                     + run)
        w.chmod(w.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        made.append(exe.name)
    if (bindir / "dot").exists() and gv.is_dir():
        subprocess.run([str(bindir / "dot"), "-c"], check=False)
    return made


def main():
    a = sys.argv[1:]
    if len(a) != 2:
        raise SystemExit(__doc__)
    prefix = pathlib.Path(a[1]).resolve()
    rpms = [] if a[0] == "--fix" else sorted(list(pathlib.Path(a[0]).glob("*.rpm")) + list(pathlib.Path(a[0]).glob("*.rpm.part01")))
    prefix.mkdir(parents=True, exist_ok=True)
    (prefix / ".tbx-prefix").touch()
    layout(prefix, rpms)
    for r in rpms:
        extract(r, prefix)
    fix_links(prefix)
    fix_libreoffice_rc(prefix)
    fix_fontconfig(prefix)
    fix_ld_scripts(prefix)
    make_libc_script(prefix)
    libs = lib_dirs(prefix)
    moved = prefer_host_libs(prefix, libs)
    made = wrappers(prefix)
    print(f"unpacked {len(rpms)} packages into {prefix}; {len(made)} programs in {prefix}/bin")
    if moved:
        print("using this system's copy of (bundled one needs a newer glibc): " + ", ".join(sorted(set(moved))))
    print(f'next: export PATH="{prefix}/bin:$PATH"')


if __name__ == "__main__":
    main()
