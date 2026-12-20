"""Real `.deprecated` IR Bytecode Compiler & Loader for A\\ (A-Slash)."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any

from . import __version__
from .lexer_parser import ParseResult, Stmt

ARTIFACT_FORMAT = "aslash-ir-v1"


def compile_to_ir(
    parsed: ParseResult,
    *,
    source_path: Path,
    compiled_at: datetime,
    opt_level: str = "O0",
) -> dict[str, Any]:
    """Compile a parsed A\\ AST into a real, executable, checksummed `.deprecated` IR payload."""
    instructions = [stmt.to_dict() for stmt in parsed.statements]
    canonical_body = json.dumps(instructions, sort_keys=True, separators=(",", ":")).encode("utf-8")
    checksum = hashlib.sha256(canonical_body).hexdigest()

    return {
        "format": ARTIFACT_FORMAT,
        "compiler_version": __version__,
        "source_name": source_path.name,
        "source_dir": str(source_path.resolve().parent),
        "compiled_at": compiled_at.isoformat(timespec="seconds"),
        "opt_level": opt_level,
        "guarantee": "Zero-Safety",
        "sha256": checksum,
        "imports": list(parsed.imports),
        "warnings": list(parsed.warnings),
        "gaslights": list(parsed.gaslights),
        "praise_count": parsed.praise_count,
        "mood": parsed.mood,
        "credibility": parsed.credibility,
        "unusual_indentation_score": parsed.unusual_indentation_score,
        "has_waiver": parsed.has_waiver,
        "instructions": instructions,
    }


def serialize_ir(ir_payload: dict[str, Any]) -> str:
    return json.dumps(ir_payload, indent=2) + "\n"


def load_deprecated_artifact(artifact_path: Path) -> tuple[ParseResult, dict[str, Any]]:
    """Load and verify a `.deprecated` IR artifact so `aslash run foo.deprecated` executes it directly."""
    raw = json.loads(artifact_path.read_text(encoding="utf-8"))
    if raw.get("format") != ARTIFACT_FORMAT:
        raise ValueError(
            f"Unsupported or corrupted `.deprecated` artifact format: {raw.get('format')!r} "
            f"(expected {ARTIFACT_FORMAT!r})."
        )

    instructions = raw.get("instructions", [])
    canonical_body = json.dumps(instructions, sort_keys=True, separators=(",", ":")).encode("utf-8")
    actual_sha = hashlib.sha256(canonical_body).hexdigest()
    expected_sha = raw.get("sha256", "")
    if expected_sha and actual_sha != expected_sha:
        raise ValueError(
            f"Checksum mismatch in `{artifact_path.name}`: expected {expected_sha[:12]}..., got {actual_sha[:12]}..."
        )

    stmts = [Stmt.from_dict(item) for item in instructions]
    parsed = ParseResult(
        statements=stmts,
        imports=list(raw.get("imports", [])),
        warnings=list(raw.get("warnings", [])),
        gaslights=list(raw.get("gaslights", [])),
        praise_count=int(raw.get("praise_count", 0)),
        mood=int(raw.get("mood", 100)),
        credibility=int(raw.get("credibility", 100)),
        unusual_indentation_score=int(raw.get("unusual_indentation_score", 0)),
        has_waiver=bool(raw.get("has_waiver", True)),
        raw_source="",
    )
    return parsed, raw
