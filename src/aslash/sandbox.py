"""Strict safety sandbox manager for A\\ (A-Slash).

All destructive, chaotic, or stateful side effects (quarantines, repo splits,
simulated .git locks, dependency wipes, build outputs) MUST occur exclusively
inside `<base_dir>/.aslash_sandbox/`. Real user files and real `.git`
directories are never modified, deleted, or locked.
"""

from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Any

SANDBOX_DIR_NAME = ".aslash_sandbox"


def default_state(now: datetime | None = None) -> dict[str, Any]:
    ts = (now or datetime.now()).isoformat(timespec="seconds")
    return {
        "schema_version": 1,
        "project_created_at": ts,
        "minor_version": 1,
        "suspended": False,
        "suspension_reason": "",
        "git_locked": False,
        "dark_mode": False,
        "quarantine": [],
        "gacha_credits": 16000,
        "gacha_pity": 0,
        "o3_unlocked": False,
        "collapse_meter": 0,
        "caffeine_doses": {},
        "packages": {
            "@aslash/core": "v200mg",
            "@aslash/undefined": "v0mg",
        },
        "legacy_errors": {},
        "alibis": {},
        "disbanded": False,
        "schism_repos": [],
        "opus_cooldown_until": "",
    }


class Sandbox:
    """Isolated sandbox directory and persistent JSON state."""

    def __init__(self, base_dir: Path | str | None = None) -> None:
        self.base_dir = Path(base_dir or Path.cwd()).resolve()
        self.root = (self.base_dir / SANDBOX_DIR_NAME).resolve()
        self.state_file = self.root / "state.json"
        self.quarantine_dir = self.root / "quarantine"
        self.repos_dir = self.root / "repos"
        self.workspace_dir = self.root / "workspace"
        self.artifacts_dir = self.root / "artifacts"
        self.fake_git_dir = self.root / "fake_git"
        self.packages_dir = self.root / "packages"
        self.docs_dir = self.root / "docs"
        self._ensure_layout()

    def _ensure_layout(self) -> None:
        for d in (
            self.root,
            self.quarantine_dir,
            self.repos_dir,
            self.workspace_dir,
            self.artifacts_dir,
            self.fake_git_dir,
            self.packages_dir,
            self.docs_dir,
        ):
            d.mkdir(parents=True, exist_ok=True)
        if not self.state_file.exists():
            self.save_state(default_state())

    def assert_inside_sandbox(self, target: Path) -> Path:
        """Guarantee that a target path stays strictly inside `.aslash_sandbox/`."""
        resolved = target.resolve()
        try:
            resolved.relative_to(self.root)
        except ValueError as exc:
            raise PermissionError(
                f"SANDBOX VIOLATION BLOCKED: Refused to touch path outside {self.root}: {resolved}"
            ) from exc
        return resolved

    def load_state(self) -> dict[str, Any]:
        self._ensure_layout()
        try:
            data = json.loads(self.state_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = default_state()
            self.save_state(data)
        defaults = default_state()
        for k, v in defaults.items():
            data.setdefault(k, v)
        return data

    def save_state(self, state: dict[str, Any]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        self.assert_inside_sandbox(self.state_file)
        self.state_file.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def reset(self) -> dict[str, Any]:
        if self.root.exists():
            self.assert_inside_sandbox(self.root)
            shutil.rmtree(self.root)
        self._ensure_layout()
        state = default_state()
        self.save_state(state)
        return state

    def stage_copy(self, source_path: Path, name: str | None = None) -> Path:
        """Copy a real file into the sandbox workspace so operations never touch the original."""
        dest = self.assert_inside_sandbox(self.workspace_dir / (name or source_path.name))
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source_path.exists() and source_path.is_file():
            shutil.copy2(source_path, dest)
        else:
            dest.write_text("// sorry, please ignore: simulated sandbox module\n", encoding="utf-8")
        return dest

    def quarantine_copy(self, source_name: str, content: str, reason: str) -> Path:
        """Place a quarantined copy strictly inside `.aslash_sandbox/quarantine/`."""
        safe_name = Path(source_name).name
        dest = self.assert_inside_sandbox(self.quarantine_dir / safe_name)
        header = f"// sorry, please ignore: QUARANTINED IN SANDBOX — {reason}\n"
        dest.write_text(header + content, encoding="utf-8")
        state = self.load_state()
        if safe_name not in state["quarantine"]:
            state["quarantine"].append(safe_name)
        self.save_state(state)
        return dest

    def lock_fake_git(self, reason: str) -> Path:
        """Create a simulated `.git` lock file strictly inside `.aslash_sandbox/fake_git/`."""
        lock_file = self.assert_inside_sandbox(self.fake_git_dir / "HEAD.lock")
        lock_file.write_text(f"LOCKED BY A\\ RISK ENGINE: {reason}\n", encoding="utf-8")
        state = self.load_state()
        state["git_locked"] = True
        self.save_state(state)
        return lock_file

    def unlock_fake_git(self) -> None:
        lock_file = self.assert_inside_sandbox(self.fake_git_dir / "HEAD.lock")
        if lock_file.exists():
            lock_file.unlink()
        state = self.load_state()
        state["git_locked"] = False
        self.save_state(state)

    def write_artifact(self, stem: str, content: str, suffix: str = ".banned") -> Path:
        dest = self.assert_inside_sandbox(self.artifacts_dir / f"{stem}{suffix}")
        dest.write_text(content, encoding="utf-8")
        return dest

    def record_legacy_error(self, error_sig: str, source_name: str = "") -> tuple[bool, int]:
        """Track runtime error persistence across minor versions (Legacy 1.8.9).

        Returns (is_promoted_to_stable_api, versions_survived).
        """
        state = self.load_state()
        ver = int(state.get("minor_version", 1))
        entry = state["legacy_errors"].get(
            error_sig,
            {"versions_seen": [], "promoted": False, "files": []},
        )
        entry.setdefault("files", [])
        if ver not in entry["versions_seen"]:
            entry["versions_seen"].append(ver)
        if source_name and source_name not in entry["files"]:
            entry["files"].append(source_name)
        if len(entry["versions_seen"]) >= 2:
            entry["promoted"] = True
            doc = self.assert_inside_sandbox(self.docs_dir / "LEGACY_189_STABLE_API.md")
            seen_count = len(entry["versions_seen"])
            doc.write_text(
                "# A\\ Legacy 1.8.9 Stable API Registry\n\n"
                f"- `{error_sig}` survived {seen_count} minor versions and is now a **Guaranteed Stable API**.\n"
                "  Attempting to fix this bug constitutes a breaking change (`E-OBLIVION`).\n",
                encoding="utf-8",
            )
        state["legacy_errors"][error_sig] = entry
        self.save_state(state)
        return bool(entry["promoted"]), len(entry["versions_seen"])

    def get_promoted_bugs_for_file(self, source_name: str) -> list[str]:
        state = self.load_state()
        promoted: list[str] = []
        for sig, entry in state.get("legacy_errors", {}).items():
            if not entry.get("promoted"):
                continue
            files = entry.get("files", [])
            if not source_name or not files or source_name in files:
                promoted.append(sig)
        return promoted

    def is_promoted_legacy_bug(self, error_sig: str) -> bool:
        state = self.load_state()
        entry = state["legacy_errors"].get(error_sig)
        return bool(entry and entry.get("promoted"))

    def bump_minor_version(self) -> int:
        state = self.load_state()
        state["minor_version"] = int(state.get("minor_version", 1)) + 1
        self.save_state(state)
        return state["minor_version"]
