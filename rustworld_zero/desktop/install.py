"""Per-user Linux desktop launcher installer for RustWorld Zero.

Does not build Rust, touch journals, start services or modify system directories.
Existing unrelated launcher/icon files are never overwritten.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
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
    # Freedesktop Exec uses double quotes and escaped reserved characters.
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    value = value.replace("$", "\\$").replace(chr(96), "\\" + chr(96)).replace("%", "%%")
    return '"' + value + '"'


def write_once(path: Path, content: str, mode: int) -> None:
    no_symlink_components(path.parent)
    path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    no_symlink_components(path)
    if path.exists():
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            return
        raise BridgeError("Refusing to overwrite existing file: " + str(path))
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())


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
