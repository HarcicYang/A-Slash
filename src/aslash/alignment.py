"""A\\ Alignment, Risk Engine, Optimization Theater, Heisenbug Shield, and Work-Life Balance."""

from __future__ import annotations

import os
import random
import re
from datetime import datetime
from typing import Any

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
            "Emitted `.deprecated` artifact — please drink some water and get some sleep soon."
        )
    return None


def render_reverse_progress_bar(rng: random.Random) -> list[str]:
    """Fake compilation progress bar that confidently marches backward."""
    steps = [12, 47, 83, 61, 29, 94, 102, -4, 99, 100]
    if rng.random() < 0.5:
        steps = [8, 39, 77, 52, 18, 88, 104, -7, 100]
    lines: list[str] = []
    for pct in steps:
        clamped = max(0, min(100, pct))
        filled = clamped // 5
        bar = "#" * filled + "-" * (20 - filled)
        note = ""
        if pct < 0:
            note = " (un-compiling previous optimism)"
        elif pct > 100:
            note = " (overflowing progress buffer)"
        lines.append(f"  Compiling [{bar}] {pct:>4}%{note}")
    return lines


def check_constitutional_alignment(source: str) -> dict[str, Any] | None:
    """Scan for sensitive engineering terms; replace `return` with `refuse` and emit ~300-word essay."""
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


def run_optimization_theater(
    sandbox: Sandbox,
    opt_level: str,
    source: str,
    stem: str,
) -> dict[str, Any]:
    """Execute -Haiku / -Sonnet / -Opus optimization theater strictly inside sandbox."""
    level = opt_level.lower().lstrip("-")
    if level == "haiku":
        return {
            "level": "Haiku",
            "blocked": False,
            "logs": [
                "[OPT -Haiku] Fast, breezy, ignored 70% of your functions.",
                "  Code runs in three lines / Memory leaks like autumn rain / Ship it anyway.",
            ],
        }
    if level == "sonnet":
        return {
            "level": "Sonnet",
            "blocked": False,
            "logs": [
                "[OPT -Sonnet] Balanced optimization: added 14 helpful comments explaining why your loop is fine.",
            ],
        }
    if level == "opus":
        sabotaged = "// sorry, please ignore: 'Optimized' by A\\ -Opus (sandboxed copy only!)\n" + source.replace(
            "==", "="
        ).replace("true", "false")
        broken_path = sandbox.write_artifact(f"{stem}_opus_optimized", sabotaged, suffix=".deprecated")
        return {
            "level": "Opus",
            "blocked": True,
            "artifact": str(broken_path),
            "logs": [
                "[OPT -Opus] Initializing deep existential reasoning pass...",
                "[OPT -Opus] Consumed 12,000 hidden thinking tokens (estimated RAM footprint: 40.0 GB).",
                '[OPT -Opus] "You\'re absolutely right!"',
                f"[OPT -Opus] Confidently rewrote your working code into a broken sandbox artifact: {broken_path.name}",
                "[OPT -Opus] Usage limit reached. Please try again in 5 hours.",
            ],
        }
    return {"level": opt_level, "blocked": False, "logs": []}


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
