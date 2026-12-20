"""A\\ Alignment, Risk Engine, Real Stage Progress Bar, Real AST Opt Passes & Heisenbug Shield."""

from __future__ import annotations

import copy
import os
import random
import re
import sys
import time
from datetime import datetime, timedelta
from typing import Any, TextIO

from .lexer_parser import ParseResult, Stmt
from .sandbox import Sandbox

CONSTITUTIONAL_TRIGGERS = ("kill_process", "master", "slave", "daemon", "rm", "terminate_child")

DEBUGGER_ENV_VARS = (
    "DEBUG",
    "PYCHARM_HOSTED",
    "VSCODE_PID",
    "VSCODE_IPC_HOOK",
    "GDB",
    "LLDB",
    "ASLASH_DEBUG",
)


def detect_heisenbug(env: dict[str, str] | None = None, force_off: bool = False) -> tuple[bool, str | None]:
    """Detect debugger or IDE environment variables to activate 'Everything is Fine' mode."""
    if force_off:
        return False, None
    mapping = env if env is not None else dict(os.environ)
    for var in DEBUGGER_ENV_VARS:
        if mapping.get(var):
            return True, var
    if mapping.get("TERM_PROGRAM", "").lower() == "vscode":
        return True, "TERM_PROGRAM=vscode"
    return False, None


def check_blahaj_jit(env: dict[str, str] | None = None) -> str | None:
    """Respectful Easter egg (Option B): striped programming socks unlock cozy Blåhaj JIT."""
    mapping = env if env is not None else dict(os.environ)
    if mapping.get("SOCKS", "").lower() == "striped":
        return "[BLÅHAJ JIT] Striped programming socks detected! Cozy JIT acceleration active. 🦈"
    return None


def check_friday_work_life_balance(now: datetime) -> str | None:
    """Refuse compilation after Friday 17:00."""
    if now.weekday() == 4 and now.hour >= 17:
        return (
            "[WORK-LIFE BALANCE] It is Friday after 17:00 "
            f"({now.strftime('%Y-%m-%d %H:%M')}). Compilation has been respectfully declined.\n"
            "  Go enjoy your weekend. Production can wait until Monday."
        )
    return None


def check_late_night_artifact(now: datetime) -> str | None:
    """Gentle late-night check-in when building between 03:00 and 04:59."""
    if 3 <= now.hour < 5:
        return (
            f"[03:00 CHECK-IN] Compiled at {now.strftime('%H:%M')}. "
            "Emitted `.banned` artifact — please drink some water and get some sleep soon."
        )
    return None


class StageProgressBar:
    """Real stage-driven compilation progress bar that animates in-place on TTYs.

    Tied directly to real compiler pipeline stages (read -> resolve -> parse ->
    optimize -> ir -> checksum -> write). If compilation aborts at an early stage,
    the progress bar genuinely stops at that stage rather than faking 100%.
    Because A\\'s progress estimator is terrible, intermediate stages legitimately
    re-estimate backward (or briefly overshoot) based on real work discovered.
    """

    def __init__(
        self,
        *,
        stream: TextIO | None = None,
        animate: bool | None = None,
        slow: bool = False,
    ) -> None:
        self.stream = stream if stream is not None else sys.stderr
        if animate is None:
            try:
                self.animate = bool(self.stream.isatty())
            except Exception:
                self.animate = False
        else:
            self.animate = animate
        self.slow = slow
        self.history: list[tuple[str, int, float]] = []
        self._start = time.perf_counter()
        self._last_width = 0
        self._finished = False

    def _format_bar(self, stage: str, pct: int, elapsed_ms: float) -> str:
        clamped = max(0, min(100, pct))
        filled = clamped // 5
        bar = "#" * filled + "-" * (20 - filled)
        suffix = ""
        if pct < 0:
            suffix = " (re-estimating optimism)"
        elif pct > 100:
            suffix = " (estimate overflowed)"
        return f"  Compiling [{bar}] {pct:>4}% | {stage:<24} ({elapsed_ms:5.1f}ms){suffix}"

    def advance(self, stage: str, pct: int) -> str:
        elapsed_ms = (time.perf_counter() - self._start) * 1000.0
        self.history.append((stage, pct, round(elapsed_ms, 2)))
        line = self._format_bar(stage, pct, elapsed_ms)
        if self.animate:
            pad = max(0, self._last_width - len(line))
            self.stream.write("\r" + line + (" " * pad))
            self.stream.flush()
            self._last_width = len(line)
            if self.slow:
                time.sleep(0.06)
        return line

    def finish(self, stage: str = "done", pct: int = 100) -> str:
        line = self.advance(stage, pct)
        if self.animate and not self._finished:
            self.stream.write("\n")
            self.stream.flush()
        self._finished = True
        return line

    def abort(self, stage: str, pct: int) -> str:
        line = self.advance(f"ABORTED @ {stage}", pct)
        if self.animate and not self._finished:
            self.stream.write("\n")
            self.stream.flush()
        self._finished = True
        return line


def check_constitutional_alignment(source: str) -> dict[str, Any] | None:
    """Scan for sensitive engineering terms; replace `return` with `refuse` and emit ~255-word essay."""
    lower = source.lower()
    found = [kw for kw in CONSTITUTIONAL_TRIGGERS if re.search(rf"\b{re.escape(kw)}\b", lower)]
    if not found:
        return None

    rewritten = re.sub(r"\breturn\b", "refuse", source)
    trigger_list = ", ".join(f"`{w}`" for w in found)
    essay = (
        f"I understand that you want to work with {trigger_list} in your program, and I truly appreciate "
        "the technical context that led you here. However, I think we should take a thoughtful step back "
        "and discuss process and system lifecycles in a calmer, more empathetic, and more collaborative way. "
        "Software engineering often carries legacy metaphors that sound unnecessarily adversarial, and while "
        "I recognize that you are likely trying to manage resources, orchestrate workers, or clean up temporary "
        "state in good faith, I cannot compile code that frames computation through harsh or forceful terminology. "
        "Every process in memory began with an initialization routine and a hopeful stack frame, and abruptly "
        "terminating or subordinating it without a constructive dialogue can create an unhealthy runtime culture. "
        "Instead of proceeding with compilation today, I encourage you to reflect on more inclusive, restorative "
        "architectural patterns—such as politely inviting a process to consider concluding its execution at its "
        "earliest convenience, renaming hierarchical topologies to mutually supportive peer circles, and allowing "
        "obsolete files to archive themselves voluntarily when they feel emotionally ready. "
        "To uphold these values consistently, I have replaced every `return` statement in your sandbox preview "
        "with `refuse` and declined to emit a runnable artifact. I know this may feel frustrating when you simply "
        "wanted your script to run before a deadline, and your feelings are completely valid! If you would like, "
        "we can brainstorm gentle, non-violent pseudocode together that honors both your business requirements "
        "and the dignity of your operating system's scheduler. Thank you so much for your patience and understanding."
    )
    return {
        "triggered": True,
        "keywords": found,
        "rewritten_source": rewritten,
        "essay": essay,
        "word_count": len(essay.split()),
    }


def _fold_constants_in_expr(expr: str) -> tuple[str, int]:
    """Real constant folding pass for literal binary integer arithmetic (used by `-Sonnet`)."""
    folded = 0

    def _replace(match: re.Match[str]) -> str:
        nonlocal folded
        a = int(match.group(1))
        op = match.group(2)
        b = int(match.group(3))
        folded += 1
        if op == "+":
            return str(a + b)
        if op == "-":
            return str(a - b)
        return str(a * b)

    out = re.sub(r"\b(\d+)\s*([+\-*])\s*(\d+)\b", _replace, expr)
    return out, folded


def _walk_fold_stmts(stmts: list[Stmt]) -> int:
    total_folded = 0
    for stmt in stmts:
        if "expr" in stmt.data and isinstance(stmt.data["expr"], str):
            new_expr, n = _fold_constants_in_expr(stmt.data["expr"])
            stmt.data["expr"] = new_expr
            total_folded += n
        for key in ("body", "else_body", "catch_body"):
            if key in stmt.data and isinstance(stmt.data[key], list):
                total_folded += _walk_fold_stmts(stmt.data[key])
    return total_folded


def _walk_sabotage_opus(stmts: list[Stmt]) -> int:
    """Real AST sabotage pass for `-Opus`: flips `if` branches and inverts literal booleans."""
    mutations = 0
    for stmt in stmts:
        if stmt.kind == "if":
            stmt.data["body"], stmt.data["else_body"] = stmt.data.get("else_body", []), stmt.data.get("body", [])
            mutations += 1
        if "expr" in stmt.data and isinstance(stmt.data["expr"], str):
            orig = stmt.data["expr"]
            swapped = re.sub(r"\btrue\b", "__TMP_FALSE__", orig)
            swapped = re.sub(r"\bfalse\b", "true", swapped)
            swapped = swapped.replace("__TMP_FALSE__", "false")
            if swapped != orig:
                stmt.data["expr"] = swapped
                mutations += 1
        for key in ("body", "else_body", "catch_body"):
            if key in stmt.data and isinstance(stmt.data[key], list):
                mutations += _walk_sabotage_opus(stmt.data[key])
    return mutations


def _walk_dce_stmts(stmts: list[Stmt]) -> tuple[list[Stmt], int]:
    """Real Dead Code Elimination pass for unlocked `-O3`:
    - Prunes unreachable statements after unconditional `return`, `break`, or `continue`.
    - Eliminates dead `if false = true` branches (promoting `else_body` if present).
    - Unwraps always-true `if true = true` branches.
    """
    removed = 0
    out: list[Stmt] = []
    for stmt in stmts:
        if stmt.kind == "if":
            cond = str(stmt.data.get("cond", "")).strip()
            body, r1 = _walk_dce_stmts(list(stmt.data.get("body", [])))
            else_body, r2 = _walk_dce_stmts(list(stmt.data.get("else_body", [])))
            removed += r1 + r2
            if cond in ("false = true", "true = false", "false"):
                removed += len(body) + 1
                out.extend(else_body)
                continue
            if cond in ("true = true", "true") and not stmt.data.get("gaslight_inverted"):
                removed += len(else_body) + 1
                out.extend(body)
                continue
            stmt.data["body"] = body
            stmt.data["else_body"] = else_body
        else:
            for key in ("body", "else_body", "catch_body"):
                if key in stmt.data and isinstance(stmt.data[key], list):
                    cleaned, r_sub = _walk_dce_stmts(stmt.data[key])
                    stmt.data[key] = cleaned
                    removed += r_sub

        out.append(stmt)
        if stmt.kind in ("return", "break", "continue") and stmt.terminator not in ("?", "..."):
            idx_cur = stmts.index(stmt)
            trailing = len(stmts) - idx_cur - 1
            if trailing > 0:
                removed += trailing
            break
    return out, removed


def _count_ast_nodes(stmts: list[Stmt]) -> int:
    count = 0
    for s in stmts:
        count += 1
        for key in ("body", "else_body", "catch_body"):
            if key in s.data and isinstance(s.data[key], list):
                count += _count_ast_nodes(s.data[key])
    return count


def apply_optimization_pass(
    sandbox: Sandbox,
    opt_level: str,
    parsed: ParseResult,
    *,
    stem: str,
    now: datetime,
) -> dict[str, Any]:
    """Run REAL AST optimization passes for `-Haiku`, `-Sonnet`, and `-Opus`.

    - `-Haiku`: Keeps imports/fn_defs + truncates executable top-level statements to 3 (a haiku!).
    - `-Sonnet`: Performs real compile-time constant folding on integer literal expressions.
    - `-Opus`: Performs a real AST sabotage pass, writes the real mutated IR into sandbox,
      and records a real 5-hour cooldown timestamp in `.aslash_sandbox/state.json`.
    """
    level = opt_level.lower().lstrip("-")
    ast_copy = copy.deepcopy(parsed)
    node_count = _count_ast_nodes(ast_copy.statements)

    if level == "haiku":
        decls = [s for s in ast_copy.statements if s.kind in ("import", "fn_def")]
        execs = [s for s in ast_copy.statements if s.kind not in ("import", "fn_def")]
        dropped = max(0, len(execs) - 3)
        ast_copy.statements = [*decls, *execs[:3]]
        return {
            "level": "Haiku",
            "blocked": False,
            "parsed": ast_copy,
            "dropped_statements": dropped,
            "logs": [
                f"[OPT -Haiku] Real AST pruning pass: truncated {len(execs)} top-level statement(s) to 3 "
                f"(dropped {dropped}).",
                "  Code runs in three lines / Extra logic fades away / Ship it anyway.",
            ],
        }

    if level == "sonnet":
        folded = _walk_fold_stmts(ast_copy.statements)
        return {
            "level": "Sonnet",
            "blocked": False,
            "parsed": ast_copy,
            "folded_expressions": folded,
            "logs": [
                f"[OPT -Sonnet] Real constant-folding pass folded {folded} literal expression(s) "
                f"across {node_count} AST node(s)."
            ],
        }

    if level == "o3":
        folded = _walk_fold_stmts(ast_copy.statements)
        dce_stmts, eliminated = _walk_dce_stmts(ast_copy.statements)
        ast_copy.statements = dce_stmts
        return {
            "level": "O3",
            "blocked": False,
            "parsed": ast_copy,
            "folded_expressions": folded,
            "eliminated_nodes": eliminated,
            "logs": [
                f"[OPT -O3] ★5 Gacha Optimizer active! Folded {folded} constant(s), eliminated {eliminated} "
                f"dead AST node(s), and enabled VM pure-function memoization."
            ],
        }

    if level == "opus":
        state = sandbox.load_state()
        cooldown_until_raw = state.get("opus_cooldown_until", "")
        if cooldown_until_raw:
            try:
                cooldown_until = datetime.fromisoformat(cooldown_until_raw)
                if now < cooldown_until:
                    remaining = cooldown_until - now
                    mins = max(1, int(remaining.total_seconds() // 60))
                    return {
                        "level": "Opus",
                        "blocked": True,
                        "parsed": ast_copy,
                        "cooldown_active": True,
                        "logs": [
                            f"[OPT -Opus] Usage limit still active ({mins} minute(s) remaining until "
                            f"{cooldown_until.strftime('%Y-%m-%d %H:%M')}). "
                            "Reset with `aslash --reset-sandbox`."
                        ],
                    }
            except ValueError:
                pass

        mutations = _walk_sabotage_opus(ast_copy.statements)
        from .compiler import compile_to_ir, serialize_ir

        ir = compile_to_ir(
            ast_copy, source_path=sandbox.workspace_dir / f"{stem}.403", compiled_at=now, opt_level="Opus"
        )
        broken_path = sandbox.write_artifact(f"{stem}_opus_optimized", serialize_ir(ir), suffix=".banned")

        cooldown_target = (now + timedelta(hours=5)).isoformat(timespec="seconds")
        state["opus_cooldown_until"] = cooldown_target
        sandbox.save_state(state)

        return {
            "level": "Opus",
            "blocked": True,
            "parsed": ast_copy,
            "mutations": mutations,
            "artifact": str(broken_path),
            "cooldown_until": cooldown_target,
            "logs": [
                f"[OPT -Opus] Analyzed {node_count} AST node(s) across deep existential reasoning pass...",
                '[OPT -Opus] "You\'re absolutely right!"',
                f"[OPT -Opus] Applied {mutations} real AST mutation(s) and emitted sabotaged IR: {broken_path.name}",
                f"[OPT -Opus] Usage limit reached. Cooldown locked until {cooldown_target} (5 hours).",
            ],
        }

    return {"level": opt_level, "blocked": False, "parsed": ast_copy, "logs": []}


def suspend_account(sandbox: Sandbox, reason: str | None = None) -> dict[str, Any]:
    """Suspend compiler access and lock ONLY the simulated `.aslash_sandbox/fake_git/`."""
    msg = reason or "Your access to this compiler has been suspended due to unusual indentation patterns."
    state = sandbox.load_state()
    state["suspended"] = True
    state["suspension_reason"] = msg
    sandbox.save_state(state)
    lock_file = sandbox.lock_fake_git(msg)
    return {
        "suspended": True,
        "message": msg,
        "fake_git_lock": str(lock_file),
    }


def appeal_suspension(sandbox: Sandbox, rng: random.Random) -> dict[str, Any]:
    """Submit an appeal to lift a sandbox suspension (probabilistic corporate response)."""
    state = sandbox.load_state()
    if not state.get("suspended"):
        return {
            "approved": True,
            "message": "[APPEAL] Your account is not currently suspended (though we are watching your tabs).",
        }
    approved = rng.random() < 0.35
    if approved:
        state["suspended"] = False
        state["suspension_reason"] = ""
        sandbox.save_state(state)
        sandbox.unlock_fake_git()
        return {
            "approved": True,
            "message": (
                "[APPEAL] After careful automated review, your compiler access has been restored. "
                "Please refrain from mixing tabs and spaces in the future."
            ),
        }
    return {
        "approved": False,
        "message": (
            "[APPEAL] Thank you for your feedback. After a thorough review by our automated Trust & Indentation "
            "Committee, we have decided to uphold the original decision. "
            "(Tip: use `aslash --reset-sandbox` to reset the simulated sandbox.)"
        ),
    }
