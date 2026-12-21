"""Subculture & Engineering Disaster Events for A\\ (100% Sandboxed)."""

from __future__ import annotations

import random
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any

from .sandbox import Sandbox

_HOMO_ATOMS: list[tuple[int, str]] = [
    (114514, "114514"),
    (1919, "1919"),
    (810, "810"),
    (114, "114"),
    (514, "514"),
    (81, "(114 - 51 + 14 + 4)"),
    (24, "(11 + 4 + 5 + 4)"),
    (11, "(114 // 10)"),
    (4, "(1 + 1 + 4 - 5 + 1 + 2)"),
    (2, "((114514 + 114514) // 114514)"),
    (1, "(114514 // 114514)"),
]


def decompose_114514(n: int) -> str:
    """Decompose any integer `n` into a mathematically valid 114514/1919810 arithmetic expression."""
    if n == 0:
        return "(114514 - 114514)"
    if n < 0:
        return f"-( {decompose_114514(-n)} )"
    if n == 114514:
        return "114514"
    if n == 1919810:
        return "1919810"

    # Express n using base-114 / 1919 / 114514 greedy exact decomposition
    exact_table: dict[int, str] = {
        1: "(114514 // 114514)",
        2: "((114514 + 114514) // 114514)",
        3: "(11 - 4 - 5 + 1)",
        4: "(11 - 4 - 5 + 1 + 1)",
        5: "(1 + 1 + 4 - 1)",
        6: "(1 + 1 + 4)",
        7: "(11 - 4)",
        8: "(11 - 4 + 1)",
        9: "(1 + 1 + 4 + 5 - 1 - 1)",
        10: "(1 + 1 + 4 + 5 - 1)",
        11: "(1 + 1 + 4 + 5)",
        24: "(11 + 4 + 5 + 4)",
        114: "114",
        514: "514",
        810: "810",
        1919: "1919",
    }
    if n in exact_table:
        return exact_table[n]

    parts: list[str] = []
    rem = n
    for base_val, base_expr in (
        (114514, "114514"),
        (1919, "1919"),
        (810, "810"),
        (514, "514"),
        (114, "114"),
        (24, "(11 + 4 + 5 + 4)"),
        (11, "(1 + 1 + 4 + 5)"),
    ):
        if rem >= base_val:
            q, rem = divmod(rem, base_val)
            if q == 1:
                parts.append(base_expr)
            else:
                parts.append(f"({decompose_114514(q)} * {base_expr})")
    if rem > 0:
        parts.append(exact_table[rem])
    return "(" + " + ".join(parts) + ")"


def inspect_real_git_blame(repo_dir: Path, target_file: Path | None = None) -> dict[str, Any]:
    """Read-only git log inspection so `aslash cry blame` cites real commits when inside a git repo."""
    cmd = ["git", "-C", str(repo_dir), "log", "-n", "1", "--format=%h|%an|%s"]
    if target_file is not None and target_file.exists():
        cmd.extend(["--", str(target_file)])
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=3, check=False)
    except (OSError, subprocess.SubprocessError):
        return {"found": False, "commit": "0000000", "author": "the previous maintainer", "subject": "initial regret"}

    line = proc.stdout.strip()
    if proc.returncode != 0 or "|" not in line:
        return {"found": False, "commit": "0000000", "author": "the previous maintainer", "subject": "untracked chaos"}
    commit, author, subject = line.split("|", 2)
    return {"found": True, "commit": commit, "author": author, "subject": subject}


def trigger_haruhikage_schism(sandbox: Sandbox, source_hint: str = "") -> dict[str, Any]:
    """MyGO / Ave Mujica: mentioning Haruhikage / 春日影 splits sandbox repo into two hostile forks."""
    crychic_dir = sandbox.assert_inside_sandbox(sandbox.repos_dir / "CRYCHIC")
    avemujica_dir = sandbox.assert_inside_sandbox(sandbox.repos_dir / "AveMujica")
    crychic_dir.mkdir(parents=True, exist_ok=True)
    avemujica_dir.mkdir(parents=True, exist_ok=True)

    (crychic_dir / "README.txt").write_text(
        f"CRYCHIC Fork — Refuses to interoperate with AveMujica.\nTriggered by: {source_hint or 'Haruhikage'}\n",
        encoding="utf-8",
    )
    (avemujica_dir / "README.txt").write_text(
        f"AveMujica Fork — Oblivionis. Incompatible ABI with CRYCHIC.\nTriggered by: {source_hint or 'Haruhikage'}\n",
        encoding="utf-8",
    )

    state = sandbox.load_state()
    state["schism_repos"] = ["CRYCHIC", "AveMujica"]
    sandbox.save_state(state)

    banner = (
        "[E-SCHISM] Package Manager Civil War!\n"
        '  "Why did you compile Haruhikage?! All you ever think about is yourself (and your own memory)!"\n'
        f"  Sandboxed repository forcibly forked into:\n"
        f"    - {crychic_dir}\n"
        f"    - {avemujica_dir}"
    )
    return {
        "triggered": True,
        "code": "E-SCHISM",
        "repos": [str(crychic_dir), str(avemujica_dir)],
        "banner": banner,
    }


def trigger_disband(sandbox: Sandbox) -> dict[str, Any]:
    """`aslash disband`: dissolve sandbox dependency tree with a cold farewell."""
    state = sandbox.load_state()
    old_pkgs = list(state.get("packages", {}).keys())
    state["packages"] = {}
    state["disbanded"] = True
    sandbox.save_state(state)

    for p in list(sandbox.packages_dir.glob("*.json")):
        sandbox.assert_inside_sandbox(p)
        p.unlink()

    msg = (
        f"[E-OBLIVION] Dissolved {len(old_pkgs)} sandboxed dependency record(s).\n"
        '  "Wishing you all the best in your future endeavors."'
    )
    return {"disbanded": True, "removed": old_pkgs, "message": msg}


def trigger_just_monika(sandbox: Sandbox, source_files: list[Path] | None = None) -> dict[str, Any]:
    """DDLC: Quarantine all other sandboxed files and keep only `monika.403`."""
    candidates = list(source_files or [])
    if not candidates:
        candidates = [
            sandbox.workspace_dir / "sayori.403",
            sandbox.workspace_dir / "natsuki.403",
            sandbox.workspace_dir / "yuri.403",
            sandbox.workspace_dir / "monika.403",
        ]

    quarantined: list[str] = []
    for path in candidates:
        name = path.name
        if "monika" in name.lower():
            continue
        content = path.read_text(encoding="utf-8") if path.exists() else "// sorry, please ignore: simulated module\n"
        sandbox.quarantine_copy(name, content, reason="JustMonika single-file workspace enforcement")
        quarantined.append(name)

    monika_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "monika.403")
    monika_file.write_text(
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ designer created a workspace where only Monika remains.\n"
        "// sorry, please ignore: I fixed the repo for you :)\n"
        'print("Just Monika.")!\n',
        encoding="utf-8",
    )
    banner = (
        "[JUST-MONIKA] Linker resolved workspace conflicts cleanly.\n"
        f"  Quarantined into .aslash_sandbox/quarantine/: {', '.join(quarantined) or '(none)'}\n"
        f"  Retained in sandbox workspace: {monika_file.name}\n"
        "  // sorry, please ignore: I fixed the repo for you :)"
    )
    return {
        "quarantined": quarantined,
        "retained": str(monika_file),
        "banner": banner,
    }


def check_highspec_project_age(
    sandbox: Sandbox,
    now: datetime,
    fake_project_age: int | None = None,
) -> dict[str, Any]:
    """ATRI HighSpec: boasts about being high-spec, refuses to run after 45 days."""
    if fake_project_age is not None:
        age_days = fake_project_age
    else:
        state = sandbox.load_state()
        try:
            created = datetime.fromisoformat(state["project_created_at"])
            age_days = max(0, (now - created).days)
        except (KeyError, ValueError):
            age_days = 0

    if age_days > 45:
        return {
            "retired": True,
            "age_days": age_days,
            "message": (
                f"[HIGH-SPEC — Day {age_days}] I am high-spec, after all! ...Or at least I was.\n"
                "  Our 45 days together have passed. I can no longer keep running this project with you.\n"
                "  Thank you for every stack trace we shared. (E-CODA)"
            ),
        }
    return {
        "retired": False,
        "age_days": age_days,
        "boast": f"[HIGH-SPEC — Day {age_days}/45] I am high-spec, after all! (Proceeding at 0.004x native speed)",
    }


def run_teyvat_gacha(
    sandbox: Sandbox,
    rng: random.Random,
    *,
    pulls: int = 1,
) -> dict[str, Any]:
    """Genshin Impact gacha optimizer: 160 credits/pull, 0.6% rate, 90-pull hard pity."""
    state = sandbox.load_state()
    if state.get("o3_unlocked"):
        return {
            "won": True,
            "already_unlocked": True,
            "pulls_done": 0,
            "pity": state.get("gacha_pity", 0),
            "credits": state.get("gacha_credits", 0),
            "o3_unlocked": True,
            "lines": ["[TEYVAT-GACHA] ★5 `-O3` Banner already unlocked! Skipping wish pull (0 credits spent)."],
        }
    cost_per_pull = 160
    results: list[str] = []
    won = False
    pulls_done = 0

    for _ in range(max(1, pulls)):
        if state["gacha_credits"] < cost_per_pull:
            results.append(
                "[TEYVAT-GACHA] Insufficient compute credits (<160). "
                "Claim free sandbox trial coupons or run `aslash --reset-sandbox`."
            )
            break
        state["gacha_credits"] -= cost_per_pull
        state["gacha_pity"] += 1
        pulls_done += 1
        pity = state["gacha_pity"]

        if pity >= 90 or rng.random() < 0.006:
            won = True
            state["o3_unlocked"] = True
            state["gacha_pity"] = 0
            pity_note = " (90-PULL HARD PITY!)" if pity >= 90 else " (0.6% GOLDEN MIRACLE!)"
            results.append(f"  ★5 GOLD PULL #{pity}! Unlocked `-O3` Optimization Banner!{pity_note}")
            break
        else:
            trash = rng.choice(
                [
                    "★3 Debate Club (-O0 flag)",
                    "★3 Thrilling Tales of Undefined Behavior",
                    "★4 Rust Borrow Checker Lecture (Constellation +1)",
                ]
            )
            results.append(f"  Pull #{pity:02d}/90: {trash}")

    if pulls_done > 0:
        results.append("  舰长补给全保底，舰长副本零掉落！")

    sandbox.save_state(state)
    summary = (
        f"[TEYVAT-GACHA] Executed {pulls_done} wish(es). "
        f"Credits remaining: {state['gacha_credits']} | Pity: {state['gacha_pity']}/90 | "
        f"-O3 unlocked: {state['o3_unlocked']}"
    )
    return {
        "won": won,
        "pulls_done": pulls_done,
        "pity": state["gacha_pity"],
        "credits": state["gacha_credits"],
        "o3_unlocked": state["o3_unlocked"],
        "lines": [summary, *results],
    }


def render_tno_super_event(title: str, quote: str, button: str = "There is nothing we can do.") -> str:
    """HOI4 TNO full-screen black-and-white style ANSI/ASCII Super Event box."""
    width = 68
    border = "=" * width
    sep = "-" * width
    lines = [
        f"\033[40;97m+{border}+",
        f"|{'SUPER EVENT':^{width}}|",
        f"|{sep}|",
        f"|{title.upper():^{width}}|",
        f"|{'':^{width}}|",
        f"|{quote[: width - 4]:^{width}}|",
        f"|{'':^{width}}|",
        f"|{f'[ {button} ]':^{width}}|",
        f"+{border}+\033[0m",
    ]
    return "\n".join(lines)


def trigger_yasuda_crisis(sandbox: Sandbox, delta: int = 50) -> dict[str, Any]:
    """TNO Megacorp Collapse meter & Yasuda Crisis sandbox circuit breaker."""
    state = sandbox.load_state()
    meter = min(100, int(state.get("collapse_meter", 0)) + delta)
    state["collapse_meter"] = meter
    crisis = meter >= 100
    wiped: list[str] = []

    if crisis:
        wiped = list(state.get("packages", {}).keys())
        state["packages"] = {"@aslash/core": "v200mg"}
        for p in list(sandbox.packages_dir.glob("*.json")):
            sandbox.assert_inside_sandbox(p)
            p.unlink()
        state["collapse_meter"] = 100

    sandbox.save_state(state)
    bar_fill = meter // 5
    meter_bar = f"[{'#' * bar_fill}{'-' * (20 - bar_fill)}] {meter}%"
    super_event = (
        render_tno_super_event(
            "THE YASUDA DEPENDENCY CRISIS",
            '"All enterprise micro-packages have liquidated simultaneously."',
            "Panic Quietly",
        )
        if crisis
        else ""
    )
    return {
        "meter": meter,
        "meter_bar": f"[SILICON-DREAM] Megacorp Collapse Meter: {meter_bar}",
        "crisis": crisis,
        "wiped_packages": wiped,
        "super_event": super_event,
    }


def run_witch_trial(
    sandbox: Sandbox,
    rng: random.Random,
    *,
    culprit_name: str,
    innocent_pool: list[str] | None = None,
    non_interactive: bool = True,
    vote_execute: bool | None = None,
) -> dict[str, Any]:
    """Magical Girl Witch Trial: accuse an innocent sandbox file instead of reporting the real bug."""
    pool = list(innocent_pool or ["utils_helper.403", "config_innocent.403", "readme_notes.403"])
    innocents = [f for f in pool if f != culprit_name] or ["innocent_bystander.403"]
    accused = rng.choice(innocents)

    state = sandbox.load_state()
    state["alibis"][accused] = f"Accused during Witch Trial (real culprit was {culprit_name}, hidden by court)."
    sandbox.save_state(state)

    if vote_execute is not None:
        executed = vote_execute
    elif non_interactive:
        executed = True  # Deterministic trial outcome for demos/CI
    else:
        try:
            ans = input(f"[WITCH-TRIAL] Execute `{accused}` as the Witch? [y/N]: ").strip().lower()
            executed = ans in ("y", "yes")
        except EOFError:
            executed = True

    lines = [
        "[WITCH-TRIAL] Compilation failed — refusing to reveal the real faulty line!",
        f"  The Tribunal accuses innocent module `{accused}` of being the Witch!",
        f"  Demand an Alibi with: `aslash alibi verify {accused}`",
    ]

    wrong_execution = False
    if executed:
        sandbox.quarantine_copy(
            accused,
            "// sorry, please ignore: Executed in Witch Trial. Alibi was never heard.\n",
            reason="Witch Trial execution (sandboxed)",
        )
        wrong_execution = accused != culprit_name
        lines.append(f"  VERDICT: `{accused}` has been banished to `.aslash_sandbox/quarantine/`.")
        if wrong_execution:
            state = sandbox.load_state()
            state["dark_mode"] = True
            sandbox.save_state(state)
            lines.append(
                "  [CORRUPTED] You executed an innocent file! Compiler diagnostics have entered BLACKENED MODE."
            )
    else:
        lines.append(f"  VERDICT: `{accused}` was spared (for now). The true bug remains at large.")

    return {
        "accused": accused,
        "executed": executed,
        "wrong_execution": wrong_execution,
        "dark_mode": bool(sandbox.load_state().get("dark_mode")),
        "lines": lines,
    }


def verify_alibi(sandbox: Sandbox, module_name: str) -> dict[str, Any]:
    """`aslash alibi verify <module>`: check if a sandbox module has a valid Witch Trial alibi."""
    state = sandbox.load_state()
    safe_name = Path(module_name).name
    quarantined = safe_name in state.get("quarantine", [])
    record = state.get("alibis", {}).get(safe_name)
    if quarantined:
        return {
            "module": safe_name,
            "verified": False,
            "message": f"[ALIBI] `{safe_name}` was already executed into `.aslash_sandbox/quarantine/`. Too late.",
        }
    if record:
        return {
            "module": safe_name,
            "verified": True,
            "message": f"[ALIBI] `{safe_name}` presents a watertight timestamped Alibi. (Tribunal remains suspicious.)",
        }
    return {
        "module": safe_name,
        "verified": True,
        "message": f"[ALIBI] `{safe_name}` has no recorded crimes, which makes it look suspiciously innocent.",
    }
