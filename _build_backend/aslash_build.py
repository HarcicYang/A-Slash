"""Minimal zero-dependency PEP 517 / PEP 660 build backend for A-Slash."""

from __future__ import annotations

import base64
import hashlib
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_pyproject() -> dict:
    with (ROOT / "pyproject.toml").open("rb") as f:
        return tomllib.load(f)


def _dist_name(name: str) -> str:
    return name.replace("-", "_")


def _metadata_text(project: dict) -> str:
    lines = [
        "Metadata-Version: 2.4",
        f"Name: {project['name']}",
        f"Version: {project['version']}",
    ]
    if "description" in project:
        lines.append(f"Summary: {project['description']}")
    if "requires-python" in project:
        lines.append(f"Requires-Python: {project['requires-python']}")
    if isinstance(project.get("license"), str):
        lines.append(f"License-Expression: {project['license']}")
    lines.append("")
    return "\n".join(lines)


def _entry_points_text(project: dict) -> str:
    scripts = project.get("scripts", {})
    if not scripts:
        return ""
    lines = ["[console_scripts]"]
    for name, target in scripts.items():
        lines.append(f"{name} = {target}")
    lines.append("")
    return "\n".join(lines)


def _wheel_text() -> str:
    return (
        "Wheel-Version: 1.0\n"
        "Generator: aslash_build 0.1\n"
        "Root-Is-Purelib: true\n"
        "Tag: py3-none-any\n"
    )


def _record_line(path: str, data: bytes) -> str:
    digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")
    return f"{path},sha256={digest},{len(data)}"


def _build_wheel_common(wheel_directory: str, editable: bool) -> str:
    data = _load_pyproject()
    project = data["project"]
    dist = _dist_name(project["name"])
    version = project["version"]
    dist_info = f"{dist}-{version}.dist-info"
    wheel_name = f"{dist}-{version}-py3-none-any.whl"
    wheel_path = Path(wheel_directory) / wheel_name

    records: list[str] = []
    with zipfile.ZipFile(wheel_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        def add_bytes(arcname: str, payload: bytes) -> None:
            zf.writestr(arcname, payload)
            records.append(_record_line(arcname, payload))

        if editable:
            pth_name = f"{dist}.pth"
            pth_payload = f"{(ROOT / 'src').resolve()}\n".encode("utf-8")
            add_bytes(pth_name, pth_payload)
        else:
            src_root = ROOT / "src"
            for file_path in sorted(src_root.rglob("*")):
                if file_path.is_file() and "__pycache__" not in file_path.parts:
                    rel = file_path.relative_to(src_root).as_posix()
                    add_bytes(rel, file_path.read_bytes())

        add_bytes(f"{dist_info}/METADATA", _metadata_text(project).encode("utf-8"))
        add_bytes(f"{dist_info}/WHEEL", _wheel_text().encode("utf-8"))
        ep = _entry_points_text(project)
        if ep:
            add_bytes(f"{dist_info}/entry_points.txt", ep.encode("utf-8"))

        record_path = f"{dist_info}/RECORD"
        records.append(f"{record_path},,")
        zf.writestr(record_path, ("\n".join(records) + "\n").encode("utf-8"))

    return wheel_name


def build_wheel(wheel_directory: str, config_settings=None, metadata_directory=None) -> str:
    return _build_wheel_common(wheel_directory, editable=False)


def build_editable(wheel_directory: str, config_settings=None, metadata_directory=None) -> str:
    return _build_wheel_common(wheel_directory, editable=True)


def get_requires_for_build_wheel(config_settings=None) -> list[str]:
    return []


def get_requires_for_build_editable(config_settings=None) -> list[str]:
    return []
