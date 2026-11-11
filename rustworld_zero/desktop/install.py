"""Per-user Linux desktop launcher installer for RustWorld Zero.

No journal changes, network listener, system-wide install or service start.
Directory traversal is anchored to open no-follow directory descriptors.
This resists symlink swaps by other UIDs, not a malicious same-UID process.
Historical security precursor: Baton B1/B5 launcher PR #24 (2026-11-10).
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import stat
import sys

from core_bridge import BridgeError, no_symlink_components

ICON = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
<rect x="8" y="8" width="112" height="112" rx="22" fill="#172439"/>
<circle cx="36" cy="42" r="12" fill="#88c3fa"/>
<circle cx="91" cy="48" r="12" fill="#c7e6a2"/>
<circle cx="64" cy="92" r="12" fill="#e9c38e"/>
<path d="M45 47 L80 49 M42 52 L59 81 M85 58 L70 82" stroke="#c4d4e8" stroke-width="5" fill="none"/>
</svg>
"""


def desktop_arg(value: str) -> str:
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise BridgeError("Control character in desktop argument")
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    value = value.replace("$", "\\$").replace(chr(96), "\\" + chr(96)).replace("%", "%%")
    return '"' + value + '"'


def _open_private_parent(parent: Path) -> int:
    """Create/open directories through dirfds without following any symlink.

    The final directory must be owned by the current effective UID and not
    writable by group/other. Intermediate directories are pinned by fd.
    """
    if not parent.is_absolute() or ".." in parent.parts:
        raise BridgeError("Installer destination must be absolute and traversal-free")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    fd = os.open("/", flags)
    try:
        for part in parent.parts[1:]:
            try:
                os.mkdir(part, 0o700, dir_fd=fd)
            except FileExistsError:
                pass
            child = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        info = os.fstat(fd)
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o022:
            raise BridgeError("Installer directory must be owned by user and not group/other writable")
        return fd
    except BaseException:
        os.close(fd)
        raise


def write_once(path: Path, content: str, mode: int) -> None:
    """Install a single immutable launcher/icon; never replace existing bytes.

    Existing identical, private, singly linked regular files are accepted.
    The final directory descriptor is held across check/create/write/fsync.
    """
    path = Path(path)
    if not path.is_absolute() or path.name in ("", ".", ".."):
        raise BridgeError("Absolute installer path required")
    data = content.encode("utf-8")
    try:
        parent_fd = _open_private_parent(path.parent)
        try:
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
            try:
                old_fd = os.open(path.name, flags, dir_fd=parent_fd)
            except FileNotFoundError:
                old_fd = None
            if old_fd is not None:
                with os.fdopen(old_fd, "rb") as existing:
                    info = os.fstat(existing.fileno())
                    if (
                        not stat.S_ISREG(info.st_mode)
                        or info.st_uid != os.geteuid()
                        or info.st_nlink != 1
                        or info.st_mode & 0o022
                        # A byte-identical .desktop file without owner execute
                        # permission cannot serve as the promised desktop shortcut.
                        # Accept stricter group/other permissions, but never a
                        # loss of required owner permissions on reinstall.
                        or (stat.S_IMODE(info.st_mode) & (mode & 0o700)) != (mode & 0o700)
                    ):
                        raise BridgeError("Unsafe existing launcher/icon file: " + str(path))
                    if existing.read(len(data) + 1) != data:
                        raise BridgeError("Refusing to overwrite existing file: " + str(path))
                return
            create_flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
            new_fd = os.open(path.name, create_flags, mode, dir_fd=parent_fd)
            try:
                with os.fdopen(new_fd, "wb") as output:
                    output.write(data)
                    output.flush()
                    os.fchmod(output.fileno(), mode)
                    os.fsync(output.fileno())
                os.fsync(parent_fd)
            except BaseException:
                try:
                    os.unlink(path.name, dir_fd=parent_fd)
                except OSError:
                    pass
                raise
        finally:
            os.close(parent_fd)
    except OSError as exc:
        raise BridgeError("Unsafe or unavailable installer path: " + str(path)) from exc


def install(core: Path, app: Path, home: Path, shortcut: bool = True) -> list[Path]:
    core, app, home = Path(core), Path(app), Path(home)
    for path in (core, app, home):
        no_symlink_components(path)
    if not core.is_file() or not os.access(core, os.X_OK):
        raise BridgeError("Build RustWorld Zero first; executable missing")
    if not app.is_file():
        raise BridgeError("Desktop app source missing")
    if not home.is_dir():
        raise BridgeError("Home directory missing")
    python = Path(sys.executable).resolve()
    no_symlink_components(python)
    if not python.is_file():
        raise BridgeError("Python interpreter missing")
    line = " ".join([
        desktop_arg(str(python)), desktop_arg(str(app)),
        "--core", desktop_arg(str(core)),
    ])
    entry = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Version=1.0\n"
        "Name=RustWorld Zero\n"
        "Comment=Local GTRCM Core/Skin research observatory\n"
        f"Exec={line}\n"
        "Icon=rustworld-zero\n"
        "Terminal=false\n"
        "Categories=Science;Education;\n"
        "StartupNotify=true\n"
    )
    icon = home / ".local/share/icons/hicolor/scalable/apps/rustworld-zero.svg"
    desktop = home / ".local/share/applications/rustworld-zero.desktop"
    write_once(icon, ICON, 0o644)
    write_once(desktop, entry, 0o755)
    outputs = [icon, desktop]
    if shortcut:
        for folder in (home / "Desktop", home / "Skrivebord"):
            if folder.is_dir():
                destination = folder / "RustWorld Zero.desktop"
                write_once(destination, entry, 0o755)
                outputs.append(destination)
                break
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--core", type=Path, required=True)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--no-shortcut", action="store_true")
    args = parser.parse_args()
    try:
        for path in install(
            args.core.expanduser().absolute(),
            Path(__file__).absolute().parent / "app.py",
            args.home.expanduser().absolute(),
            shortcut=not args.no_shortcut,
        ):
            print(path)
    except (BridgeError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
