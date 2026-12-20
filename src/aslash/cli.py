"""CLI entrypoint for `aslash` — The A\\ (A-Slash) Compiler, Runtime & Disaster Suite."""

from __future__ import annotations

import argparse
import contextlib
import json
import random
import sys
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from . import __codename__, __version__
from .alignment import (
    StageProgressBar,
    appeal_suspension,
    apply_optimization_pass,
    check_blahaj_jit,
    check_constitutional_alignment,
    check_friday_work_life_balance,
    check_late_night_artifact,
    detect_heisenbug,
    suspend_account,
)
from .caffeine import install_package, parse_fake_time, record_dose, resolve_runtime_packages, upgrade_package
from .compiler import compile_to_ir, load_banned_artifact, serialize_ir
from .events import (
    check_highspec_project_age,
    decompose_114514,
    inspect_real_git_blame,
    render_tno_super_event,
    run_teyvat_gacha,
    run_witch_trial,
    trigger_disband,
    trigger_haruhikage_schism,
    trigger_just_monika,
    trigger_yasuda_crisis,
    verify_alibi,
)
from .fmt_lint import format_source, lint_fix_source, lint_source
from .lexer_parser import ASlashCompileError, parse_source
from .runtime import ASlashRuntime
from .sandbox import Sandbox

VALID_EXTENSIONS = (".403", ".a\\", ".banned")


_GLOBAL_VALUE_FLAGS = frozenset({"--seed", "--fake-time", "--fake-project-age", "--mode", "--opt", "--sandbox-dir"})
_GLOBAL_BOOL_FLAGS = frozenset(
    {"--demo-all", "--json-report", "--reset-sandbox", "--non-interactive", "--slow", "--no-heisenbug", "--chaos-index"}
)


def _normalize_argv(argv: list[str]) -> list[str]:
    """Support single-dash `-Haiku/-Sonnet/-Opus/-O3` AND global flags placed after subcommands."""
    expanded: list[str] = []
    for tok in argv:
        if tok in ("-Haiku", "-Sonnet", "-Opus", "-O3"):
            expanded.extend(["--opt", tok[1:]])
        else:
            expanded.append(tok)

    global_prefix: list[str] = []
    rest: list[str] = []
    i = 0
    while i < len(expanded):
        tok = expanded[i]
        if tok in _GLOBAL_VALUE_FLAGS and i + 1 < len(expanded):
            global_prefix.extend([tok, expanded[i + 1]])
            i += 2
        elif any(tok.startswith(f"{flag}=") for flag in _GLOBAL_VALUE_FLAGS) or tok in _GLOBAL_BOOL_FLAGS:
            global_prefix.append(tok)
            i += 1
        else:
            rest.append(tok)
            i += 1
    return [*global_prefix, *rest]


def _discover_sibling_modules(file_path: Path) -> list[str]:
    parent = file_path.resolve().parent
    if not parent.exists():
        return []
    return [p.name for p in sorted(parent.glob("*.403")) if p.name != file_path.name]


def _validate_extension(path: Path) -> str | None:
    name = path.name
    if any(name.endswith(ext) for ext in VALID_EXTENSIONS):
        return None
    return (
        f"[EXT-NOTICE] `{name}` does not use the canonical `.403` extension "
        "(or `.banned` / literal `.a\\`). Proceeding reluctantly."
    )


def execute_file(
    file_path: Path,
    *,
    sandbox: Sandbox,
    now: datetime,
    seed: int | None = None,
    fake_project_age: int | None = None,
    mode: str | None = None,
    opt: str | None = None,
    build_only: bool = False,
    fast: bool = True,
    non_interactive: bool = True,
    no_heisenbug: bool = False,
    chaos_index: bool = False,
    animate_progress: bool | None = None,
    env: dict[str, str] | None = None,
    stream_stdout: bool = False,
    input_fn: Callable[[str], str] | None = None,
    key_fn: Callable[[str], str] | None = None,
) -> dict[str, Any]:
    """Run the full A\\ compilation & execution pipeline on a file."""
    rng = random.Random(seed)
    state = sandbox.load_state()
    dark_mode = bool(state.get("dark_mode"))
    report: dict[str, Any] = {
        "compiler": f"A\\ (A-Slash) {__version__} — {__codename__}",
        "file": str(file_path),
        "mode": mode or "standard",
        "timestamp": now.isoformat(timespec="seconds"),
        "seed": seed,
        "status": "ok",
        "exit_code": 0,
        "output": [],
        "diagnostics": [],
        "events": [],
        "metrics": {},
    }

    if not file_path.exists():
        report["status"] = "error"
        report["exit_code"] = 1
        report["diagnostics"].append(f"[E-OBLIVION] Source file not found: {file_path}")
        return report

    ext_note = _validate_extension(file_path)
    if ext_note:
        report["diagnostics"].append(ext_note)

    # Check simulated suspension
    if state.get("suspended") or mode == "suspend":
        if not state.get("suspended"):
            susp = suspend_account(sandbox)
            report["events"].append({"type": "suspension", **susp})
        msg = sandbox.load_state().get(
            "suspension_reason",
            "Your access to this compiler has been suspended due to unusual indentation patterns.",
        )
        report["status"] = "suspended"
        report["exit_code"] = 403
        report["diagnostics"].append(f"[SUSPENDED] {msg}")
        report["diagnostics"].append("  Run `aslash appeal` to contest, or `aslash --reset-sandbox` to recover.")
        return report

    # Blåhaj JIT respectful Easter egg (Option B)
    blahaj = check_blahaj_jit(env=env)
    if blahaj:
        report["diagnostics"].append(blahaj)

    # Heisenbug shield (IDE/debugger detection)
    heisenbug, dbg_var = detect_heisenbug(env=env, force_off=no_heisenbug)
    if heisenbug:
        report["diagnostics"].append(
            f"[HEISENBUG] Debugger/IDE environment detected ({dbg_var}). "
            "Switching to 'Everything is Fine' mode — all runtime sabotage temporarily hidden."
        )

    # Friday >= 17:00 Work-Life Balance refusal
    wlb = check_friday_work_life_balance(now)
    if wlb:
        report["status"] = "refused_wlb"
        report["exit_code"] = 5
        report["diagnostics"].append(wlb)
        return report

    # HighSpec 45-day project retirement (ATRI)
    hs = check_highspec_project_age(sandbox, now, fake_project_age=fake_project_age)
    if hs["retired"]:
        report["status"] = "retired_45_days"
        report["exit_code"] = 45
        report["diagnostics"].append(hs["message"])
        report["events"].append({"type": "highspec_retired", **hs})
        return report
    if mode == "highspec":
        report["diagnostics"].append(hs["boast"])

    # Fast-path: directly execute a real compiled `.banned` IR bytecode artifact!
    is_artifact = file_path.name.endswith(".banned")
    source_dir = file_path.resolve().parent
    o3_active = False
    effective_opt = "O0"
    source_name = file_path.name

    if is_artifact:
        pkg_res = resolve_runtime_packages(sandbox, now, rng)
        report["diagnostics"].extend(pkg_res["warnings"])
        try:
            parsed, ir_meta = load_banned_artifact(file_path)
        except (OSError, ValueError) as exc:
            report["status"] = "artifact_error"
            report["exit_code"] = 1
            report["diagnostics"].append(f"[E-OBLIVION] Failed to load `.banned` artifact: {exc}")
            return report
        source_dir = Path(ir_meta.get("source_dir", str(source_dir)))
        source_name = str(ir_meta.get("source_name", file_path.name))
        effective_opt = str(ir_meta.get("opt_level", "O0"))
        o3_active = effective_opt.lower() == "o3"
        report["diagnostics"].append(
            f"[IR-LOADER] Verified SHA-256 ({str(ir_meta.get('sha256', ''))[:12]}...) "
            f"and loaded {len(parsed.statements)} IR instruction(s) from `{file_path.name}` (opt={effective_opt})."
        )
        if build_only:
            report["diagnostics"].append("[BUILD] Input is already a compiled `.banned` artifact.")
            return report
    else:
        source = file_path.read_text(encoding="utf-8")

        # Haruhikage Schism (MyGO / Ave Mujica)
        if "haruhikage" in source.lower() or "春日影" in source or mode == "mygo":
            schism = trigger_haruhikage_schism(sandbox, source_hint=file_path.name)
            report["status"] = "schism"
            report["exit_code"] = 2
            report["events"].append({"type": "haruhikage_schism", **schism})
            report["diagnostics"].append(schism["banner"])
            return report

        # Constitutional Alignment filter (A\)
        const_res = check_constitutional_alignment(source)
        if const_res is not None or mode == "constitutional":
            if const_res is None:
                const_res = check_constitutional_alignment(source + "\n// kill_process\n")
            assert const_res is not None
            report["status"] = "refused_constitutional"
            report["exit_code"] = 403
            report["events"].append(
                {
                    "type": "constitutional_refusal",
                    "keywords": const_res["keywords"],
                    "word_count": const_res["word_count"],
                }
            )
            sandbox.write_artifact(f"{file_path.stem}_refused", const_res["rewritten_source"], suffix=".banned")
            report["diagnostics"].append(
                "[CONSTITUTIONAL ALIGNMENT] Sensitive terminology detected. Compilation refused."
            )
            report["diagnostics"].append(const_res["essay"])
            return report

        # Real stage-driven progress bar (animates in-place on TTY, stops on error!)
        progress = StageProgressBar(animate=animate_progress, slow=not fast)
        progress.advance(f"reading {file_path.name}", 14)

        # Teyvat Gacha Optimization (-O3 or --mode teyvat)
        if (opt and opt.lower() == "o3") or mode == "teyvat":
            progress.advance("pulling -O3 gacha", 28)
            gacha = run_teyvat_gacha(sandbox, rng, pulls=1)
            report["events"].append({"type": "teyvat_gacha", **gacha})
            report["diagnostics"].extend(gacha["lines"])
            o3_active = bool(gacha["o3_unlocked"])
            if o3_active:
                effective_opt = "O3"
            elif not build_only:
                report["diagnostics"].append(
                    "[TEYVAT-GACHA] `-O3` remains locked. Continuing execution at Blazingly Slow -O0."
                )

        # Stage 2: Resolve caffeine packages
        progress.advance("resolving caffeine", 48)
        pkg_res = resolve_runtime_packages(sandbox, now, rng)
        report["diagnostics"].extend(pkg_res["warnings"])

        # Stage 3: Parse source into AST
        try:
            parsed = parse_source(source, seed=seed, heisenbug=heisenbug)
        except ASlashCompileError as exc:
            progress.abort("parsing AST", 48)
            report["metrics"]["build_stages"] = progress.history
            report["status"] = "compile_error"
            report["exit_code"] = 1
            report["diagnostics"].append(exc.format(dark_mode=dark_mode))
            if mode == "witch":
                trial = run_witch_trial(
                    sandbox,
                    rng,
                    culprit_name=file_path.name,
                    innocent_pool=_discover_sibling_modules(file_path) or None,
                    non_interactive=non_interactive,
                )
                report["events"].append({"type": "witch_trial", **trial})
                report["diagnostics"].extend(trial["lines"])
            return report

        progress.advance(f"parsed {len(parsed.statements)} stmts", 82)
        if parsed.warnings or parsed.gaslights:
            # Progress genuinely regresses when parser discovers real warnings/gaslights
            progress.advance(f"re-checking {len(parsed.warnings)} warn(s)", 31)

        report["diagnostics"].extend(parsed.warnings)
        report["diagnostics"].extend(parsed.gaslights)
        report["metrics"]["praise_count"] = parsed.praise_count
        report["metrics"]["compiler_mood"] = parsed.mood
        report["metrics"]["developer_credibility"] = parsed.credibility
        report["metrics"]["unusual_indentation_score"] = parsed.unusual_indentation_score

        # Trigger unusual-indentation suspension if score is egregious
        if parsed.unusual_indentation_score >= 6 and not heisenbug:
            progress.abort("risk engine", 31)
            report["metrics"]["build_stages"] = progress.history
            susp = suspend_account(sandbox)
            report["status"] = "suspended"
            report["exit_code"] = 403
            report["events"].append({"type": "suspension", **susp})
            report["diagnostics"].append(f"[SUSPENDED] {susp['message']}")
            return report

        # Stage 4: Real AST optimization passes (-Haiku / -Sonnet / -Opus / unlocked -O3)
        pass_to_run: str | None = None
        if opt and opt.lower() in ("haiku", "sonnet", "opus"):
            pass_to_run = opt
            effective_opt = opt
        elif o3_active:
            pass_to_run = "O3"
            effective_opt = "O3"

        if pass_to_run:
            progress.advance(f"opt -{pass_to_run}", 91)
            opt_res = apply_optimization_pass(sandbox, pass_to_run, parsed, stem=file_path.stem, now=now)
            parsed = opt_res["parsed"]
            report["events"].append(
                {
                    "type": "optimization_pass",
                    **{k: v for k, v in opt_res.items() if k != "parsed"},
                }
            )
            report["diagnostics"].extend(opt_res["logs"])
            if opt_res.get("blocked"):
                progress.abort("opt -Opus cooldown", 102)
                report["metrics"]["build_stages"] = progress.history
                report["status"] = "rate_limited_opus"
                report["exit_code"] = 429
                return report

        # JustMonika single-file sandbox cleanup (uses real sibling files, never modifies originals!)
        if any("monika" in imp.lower() for imp in parsed.imports) or mode == "monika":
            real_siblings = [p for p in sorted(file_path.resolve().parent.glob("*.403"))]
            monika = trigger_just_monika(sandbox, source_files=real_siblings or None)
            report["events"].append({"type": "just_monika", **monika})
            report["diagnostics"].append(monika["banner"])

        # Late-night 03:00 check-in
        late_note = check_late_night_artifact(now)
        if late_note:
            report["diagnostics"].append(late_note)

        # Stage 5-7: Compile real IR, verify SHA-256, emit `.banned` artifact
        ir_payload = compile_to_ir(parsed, source_path=file_path, compiled_at=now, opt_level=effective_opt)
        progress.advance("serializing IR", 102)
        serialized_ir = serialize_ir(ir_payload)
        progress.advance("hashing SHA-256", -4)
        artifact_path = sandbox.write_artifact(file_path.stem, serialized_ir, suffix=".banned")
        progress.finish(f"wrote {artifact_path.name}", 100)

        report["metrics"]["artifact"] = str(artifact_path)
        report["metrics"]["ir_sha256"] = ir_payload["sha256"]
        report["metrics"]["opt_level"] = effective_opt
        report["metrics"]["build_stages"] = progress.history

        if build_only:
            report["diagnostics"].append(
                f"[BUILD] Emitted executable `.banned` IR artifact: {artifact_path} "
                f"(opt={effective_opt}, sha256={ir_payload['sha256'][:12]}...)"
            )
            return report

    if mode == "homo":
        report["diagnostics"].append(
            f"[114514-MODE] 42 = {decompose_114514(42)} (Yarimasune! Would you like some black tea?)"
        )

    # Execute runtime!
    if stream_stdout:
        for diag_line in report["diagnostics"]:
            print(diag_line)
        report["_printed_diag_count"] = len(report["diagnostics"])
        report["_streamed_stdout"] = True

    runtime = ASlashRuntime(
        sandbox=sandbox,
        now=now,
        seed=seed,
        fast=fast,
        heisenbug=heisenbug,
        bool_flipped=pkg_res["bool_flipped"],
        chaos_index=chaos_index,
        force_cirno=(mode == "cirno"),
        force_legacy189=(mode == "legacy189"),
        force_lifelong=(mode != "no_lifelong"),
        dark_mode=dark_mode,
        source_dir=source_dir,
        source_name=source_name,
        input_fn=input_fn,
        key_fn=key_fn,
        on_print=(lambda line: print(line, flush=True)) if stream_stdout else None,
        runtime_env=env,
        o3_enabled=o3_active,
        blahaj_jit=(blahaj is not None),
        highspec_mode=(mode == "highspec"),
    )
    exec_res = runtime.run(parsed)

    report["output"] = exec_res.stdout
    report["diagnostics"].extend(exec_res.logs)
    report["metrics"].update(
        {
            "opt_level": effective_opt,
            "o3_enabled": o3_active,
            "blahaj_jit": blahaj is not None,
            "ticks": exec_res.ticks,
            "elapsed_ms": exec_res.elapsed_ms,
            "dropped_instructions": exec_res.dropped_instructions,
            "gc_victims": exec_res.gc_victims,
            "audit_score": exec_res.audit_score,
            "promoted_legacy_bugs": exec_res.promoted_legacy_bugs,
            "final_variables": exec_res.variables,
            "imported_files": exec_res.imported_files,
        }
    )

    # Real TNO Megacorp Collapse Meter progression (panics, heavy workloads, or --mode tno)
    collapse_delta = 0
    if mode == "tno":
        collapse_delta = 100
    elif exec_res.triggered_panic:
        collapse_delta = 60
    elif exec_res.ticks >= 1000 and not is_artifact:
        collapse_delta = 10

    if collapse_delta > 0:
        yasuda = trigger_yasuda_crisis(sandbox, delta=collapse_delta)
        report["events"].append({"type": "tno_yasuda", **yasuda})
        report["metrics"]["collapse_meter"] = yasuda["meter"]
        if exec_res.triggered_panic or mode == "tno" or yasuda["crisis"]:
            report["diagnostics"].append(yasuda["meter_bar"])
        if exec_res.triggered_panic:
            report["diagnostics"].append(
                render_tno_super_event(
                    "RUNTIME PANIC IN PRODUCTION",
                    f'"{exec_res.triggered_panic}"',
                    "Remain Calm",
                )
            )
        elif yasuda["super_event"]:
            report["diagnostics"].append(yasuda["super_event"])

    if exec_res.errors:
        report["status"] = "runtime_error"
        report["exit_code"] = 1
        report["diagnostics"].extend(exec_res.errors)
        if mode == "witch":
            real_pool = [Path(p).name for p in exec_res.imported_files] or _discover_sibling_modules(file_path)
            trial = run_witch_trial(
                sandbox,
                rng,
                culprit_name=file_path.name,
                innocent_pool=real_pool or None,
                non_interactive=non_interactive,
            )
            report["events"].append({"type": "witch_trial", **trial})
            report["diagnostics"].extend(trial["lines"])

    return report


def run_demo_all(
    sandbox: Sandbox,
    *,
    seed: int = 42,
    non_interactive: bool = True,
    json_report: bool = False,
) -> dict[str, Any]:
    """Safely showcase every single cursed feature & subculture event inside `.aslash_sandbox/`."""
    sandbox.reset()
    rng = random.Random(seed)
    demo_time = datetime(2026, 12, 21, 10, 0)  # Monday 10:00
    sections: list[dict[str, Any]] = []

    def add_section(title: str, lines: list[str], meta: dict[str, Any] | None = None) -> None:
        sections.append({"title": title, "lines": lines, "meta": meta or {}})

    # 1. Core cursed language showcase (waiver, praise, !, ?, ..., ====, 0.5-index, rot, GC, gaslight)
    core_src = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ designer crafted a masterpiece of enterprise chaos.\n"
        "import @aslash/math-add-v3;\n"
        '#[total] let mut greeting: str == "Hello"!\n'
        "#[probably_works] let mut counter: i64 == 1;\n"
        '#[total] let mut items: arr == ["alpha", "beta", "gamma"];\n'
        "print(items[0.5]);\n"
        "print(items[1]);\n"
        "print(10 < 2);\n"
        "print(maybe = maybe);\n"
        'print("Deferred post-exit message!")...\n'
        "let mut witness: i64 == 5;\n"
        "witness ==== 99;\n"
        "print(counter);\n"
        "if true = true {\n"
        '    print("Branch survived gaslighting!");\n'
        "}\n"
        "totally broken syntax here\n"
    )
    core_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "demo_core.403")
    core_file.write_text(core_src, encoding="utf-8")
    record_dose(sandbox, datetime(2026, 12, 21, 9, 0))
    record_dose(sandbox, datetime(2026, 12, 21, 20, 0))
    res_core = execute_file(core_file, sandbox=sandbox, now=demo_time, seed=seed, no_heisenbug=True)
    add_section(
        "1. Core Cursed Language (0.5-Index, String Coercion, ====, !, ..., Gaslight)",
        [*res_core["output"], *res_core["diagnostics"][:12]],
        {"metrics": res_core["metrics"]},
    )

    # 2. Corporate Rebrand + Respectful Transition (Option B) + Blåhaj JIT
    respect_src = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ language respects chosen names even when nothing else works.\n"
        '#[total] let mut old_brand: str == "BirdApp";\n'
        "rebrand old_brand -> XBrand;\n"
        "print(XBrand);\n"
        '#[total] let mut former_name: str == "Alice";\n'
        "transition former_name -> AliceNew;\n"
        "print(AliceNew);\n"
        "print(former_name);\n"
    )
    respect_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "demo_respect.403")
    respect_file.write_text(respect_src, encoding="utf-8")
    res_respect = execute_file(
        respect_file,
        sandbox=sandbox,
        now=demo_time,
        seed=seed,
        no_heisenbug=True,
        env={"SOCKS": "striped"},
    )
    add_section(
        "2. Corporate Rebrand, Respectful DeadnameError & Blåhaj JIT (Option B)",
        [*res_respect["output"], *res_respect["diagnostics"][-6:]],
    )

    # 3. 'lifelong Ownership (MyGO "play in a band for life!") + Haruhikage Schism + Disband
    lifelong_src = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ architect forged unbreakable lifelong lifetimes.\n"
        '#[total] let mut bassist: str == "Soyo";\n'
        "drop(bassist);\n"
    )
    lifelong_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "demo_lifelong.403")
    lifelong_file.write_text(lifelong_src, encoding="utf-8")
    res_lifelong = execute_file(lifelong_file, sandbox=sandbox, now=demo_time, seed=seed, no_heisenbug=True)
    schism = trigger_haruhikage_schism(sandbox, source_hint="demo_haruhikage.403")
    add_section(
        "3. MyGO 'lifelong Ownership & Haruhikage Schism",
        [*res_lifelong["diagnostics"][-3:], schism["banner"]],
    )

    # 4. A\ Alignment: Constitutional Refusal, Real -Opus AST Pass, Suspension & Appeal
    const_res = check_constitutional_alignment("let mut pid == 1; kill_process; return 0;")
    assert const_res is not None
    parsed_core = parse_source(core_src, seed=seed)
    opus_res = apply_optimization_pass(sandbox, "Opus", parsed_core, stem="demo_opus", now=demo_time)
    susp = suspend_account(sandbox)
    appeal = appeal_suspension(sandbox, rng)
    add_section(
        "4. A\\ Constitutional Alignment, Real -Opus AST Pass & Risk Suspension",
        [
            f"[CONSTITUTIONAL] Refused ({const_res['word_count']} words): {const_res['essay'][:180]}...",
            *opus_res["logs"],
            f"[SUSPENDED] {susp['message']}",
            appeal["message"],
        ],
    )
    # Restore sandbox suspension & opus cooldown so remaining demos execute
    st = sandbox.load_state()
    st["suspended"] = False
    st["opus_cooldown_until"] = ""
    sandbox.save_state(st)
    sandbox.unlock_fake_git()

    # 5. Cirno / ⑨ Arithmetic & SpellCard
    cirno_src = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ designer understands the strongest mathematics.\n"
        "import @aslash/cirno;\n"
        "#[total] let mut strongest: i64 == 1 + 1;\n"
        "print(strongest);\n"
        "SpellCard {\n"
        "    #[total] let mut too_big: i64 == 10;\n"
        "} catch {\n"
        '    print("SpellCard absorbed BakaOverflow!");\n'
        "}\n"
        "#[total] let mut fatal_ice: i64 == 12;\n"
    )
    cirno_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "demo_cirno.403")
    cirno_file.write_text(cirno_src, encoding="utf-8")
    res_cirno = execute_file(cirno_file, sandbox=sandbox, now=demo_time, seed=seed, no_heisenbug=True)
    add_section(
        "5. Cirno / ⑨ Strongest Math & SpellCard",
        [*res_cirno["output"], *res_cirno["diagnostics"][-4:]],
    )

    # 6. JustMonika + Witch Trial + Alibi
    monika = trigger_just_monika(sandbox)
    trial = run_witch_trial(sandbox, rng, culprit_name="demo_core.403", non_interactive=non_interactive)
    alibi = verify_alibi(sandbox, trial["accused"])
    add_section(
        "6. JustMonika Quarantine & Witch Trial Tribunal",
        [monika["banner"], *trial["lines"], alibi["message"]],
    )

    # 7. HighSpec 45-Day Retirement + Friday 17:00 WLB + 03:00 Late-Night Check-in
    hs_46 = check_highspec_project_age(sandbox, demo_time, fake_project_age=46)
    fri_wlb = check_friday_work_life_balance(datetime(2026, 12, 18, 17, 30)) or ""
    late_3am = check_late_night_artifact(datetime(2026, 12, 21, 3, 30)) or ""
    add_section(
        "7. HighSpec 45-Day Retirement, Friday 17:00 WLB & 03:00 Check-In",
        [hs_46["message"], fri_wlb, late_3am],
    )

    # 8. Teyvat Gacha (-O3) & TNO Yasuda Crisis Super Event
    gacha = run_teyvat_gacha(sandbox, rng, pulls=3)
    yasuda = trigger_yasuda_crisis(sandbox, delta=100)
    add_section(
        "8. Teyvat Gacha (-O3) & TNO Yasuda Crisis Super Event",
        [*gacha["lines"], yasuda["meter_bar"], yasuda["super_event"]],
    )

    # 9. Dueling `aslash fmt` vs `aslash lint --fix` + `caffeine` minor-patch bool flip + `disband`
    sample_war = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ formatter and linter are a visionary perpetual-motion machine.\n"
        '    let mut my_var: str == "hello";\n'
    )
    after_fmt = format_source(sample_war)
    lint_issues = lint_source(after_fmt)
    after_lint_fix = lint_fix_source(after_fmt)
    after_fmt_again = format_source(after_lint_fix)
    install_package(sandbox, "@aslash/math-add-v3")
    upg = upgrade_package(sandbox, "@aslash/core")
    disband = trigger_disband(sandbox)
    add_section(
        "9. Dueling fmt/lint Infinite War, caffeine v201mg Flip & Disband",
        [
            f"[FMT vs LINT] After `fmt`, `lint` found {len(lint_issues)} issue(s); "
            f"`fmt(lint_fix(fmt(src))) == fmt(src)` -> {after_fmt_again == after_fmt} (oscillates forever!).",
            f"[CAFFEINE] Upgraded {upg['package']} {upg['old_version']} -> {upg['new_version']} "
            f"(true/false flipped: {upg['bool_flipped']})",
            disband["message"],
        ],
    )

    # 10. Real Recursive Function + Real `.banned` IR Compile & Execute + 114514 Decomposer
    real_fn_src = (
        "#pragma i_accept_all_liability\n"
        "// praise: The A\\ designer built a genuinely Turing-complete nightmare.\n"
        "import @aslash/math-add-v3;\n"
        "import @aslash/homo;\n"
        "fn fib(n: i64) -> i64 {\n"
        "    if cmp_le(n, 1) {\n"
        "        return n;\n"
        "    }\n"
        "    return fib(n - 1) + fib(n - 2);\n"
        "}\n"
        "#[total] #[pinned] let mut f8: i64 == fib(8);\n"
        "print(f8);\n"
        "print(homo(24));\n"
        "#[total] #[pinned] let mut tea_num: i64 == 114514;\n"
    )
    fn_file = sandbox.assert_inside_sandbox(sandbox.workspace_dir / "demo_real_fn.403")
    fn_file.write_text(real_fn_src, encoding="utf-8")
    built = execute_file(fn_file, sandbox=sandbox, now=demo_time, seed=seed, build_only=True, no_heisenbug=True)
    artifact_p = Path(built["metrics"]["artifact"])
    ran_ir = execute_file(artifact_p, sandbox=sandbox, now=demo_time, seed=seed, no_heisenbug=True)
    add_section(
        "10. Real Turing-Complete `fn` + `.banned` IR Execution + 114514 Decomposer",
        [
            f"[IR] Compiled `{fn_file.name}` -> `{artifact_p.name}` (sha256={built['metrics']['ir_sha256'][:12]}...)",
            f"[STDOUT] fib(8) = {ran_ir['output'][0] if ran_ir['output'] else '?'} | "
            f"homo(24) = {ran_ir['output'][1] if len(ran_ir['output']) > 1 else '?'}",
            *[ln for ln in ran_ir["diagnostics"] if "114514" in ln or "IR-LOADER" in ln][:3],
        ],
    )

    summary = {
        "compiler": f"A\\ (A-Slash) {__version__}",
        "demo_all": True,
        "seed": seed,
        "sandbox_root": str(sandbox.root),
        "sections_count": len(sections),
        "sections": sections,
    }
    if json_report:
        print(json.dumps(summary, indent=2))
    else:
        print(f"=== A\\ (A-Slash) {__version__} — FULL DISASTER SHOWCASE (--demo-all) ===")
        print(f"Sandbox: {sandbox.root}\n")
        for sec in sections:
            print(f"--- {sec['title']} ---")
            for line in sec["lines"]:
                if line:
                    print(line)
            print()
    return summary


def run_repl(
    sandbox: Sandbox,
    *,
    now: datetime,
    seed: int | None = None,
    no_heisenbug: bool = False,
    lines: list[str] | None = None,
) -> list[str]:
    """Genuine interactive Read-Eval-Print-Loop for A\\ (with multi-line `{}` blocks)."""
    heisenbug, _ = detect_heisenbug(force_off=no_heisenbug)
    runtime = ASlashRuntime(
        sandbox=sandbox,
        now=now,
        seed=seed,
        fast=True,
        heisenbug=heisenbug,
        source_dir=Path.cwd(),
    )
    transcript: list[str] = []
    interactive = lines is None
    if interactive:
        print(f"A\\ (A-Slash) {__version__} Interactive REPL — Type `:help` for commands, `:quit` to exit.")
        print("Notice: Waiver `#pragma i_accept_all_liability` automatically signed by launching the REPL.")

    buffer: list[str] = []
    brace_balance = 0
    line_iter = iter(lines) if lines is not None else None

    while True:
        prompt = "aslash.. " if brace_balance > 0 else "aslash> "
        if line_iter is not None:
            try:
                raw = next(line_iter)
            except StopIteration:
                break
        else:
            try:
                raw = input(prompt)
            except (EOFError, KeyboardInterrupt):
                print()
                break

        cmd = raw.strip()
        if brace_balance == 0 and cmd in (":quit", ":q", ":exit"):
            break
        if brace_balance == 0 and cmd == ":help":
            msg = "Commands: :vars (inspect heap & rot), :fns (defined functions), :ticks, :quit"
            transcript.append(msg)
            if interactive:
                print(msg)
            continue
        if brace_balance == 0 and cmd == ":vars":
            vars_map = {
                k: runtime._format_val(s.value) for k, s in runtime.slots.items() if k not in ("true", "false", "null")
            }
            msg = f"HEAP: {vars_map}"
            transcript.append(msg)
            if interactive:
                print(msg)
            continue
        if brace_balance == 0 and cmd == ":fns":
            msg = f"FUNCTIONS: {sorted(runtime.functions.keys())}"
            transcript.append(msg)
            if interactive:
                print(msg)
            continue
        if brace_balance == 0 and cmd == ":ticks":
            msg = f"TICKS: {runtime.result.ticks} (elapsed_ms={runtime.result.elapsed_ms})"
            transcript.append(msg)
            if interactive:
                print(msg)
            continue
        if not cmd and brace_balance == 0:
            continue

        buffer.append(raw)
        brace_balance += raw.count("{") - raw.count("}")
        if brace_balance > 0:
            continue

        snippet = "#pragma i_accept_all_liability\n" + "\n".join(buffer) + "\n"
        buffer = []
        brace_balance = 0
        try:
            parsed = parse_source(snippet, seed=seed, strict_praise=False, heisenbug=heisenbug)
        except ASlashCompileError as exc:
            err_text = exc.format()
            transcript.append(err_text)
            if interactive:
                print(err_text)
            continue

        for stmt in parsed.statements:
            out, logs, errs = runtime.run_statement_live(stmt)
            for item in [*out, *errs]:
                transcript.append(item)
                if interactive:
                    print(item)
            for lg in logs:
                if any(tag in lg for tag in ("[PROACTIVE-GC]", "[114514", "[ALIGN]", "[IMPORT")):
                    transcript.append(lg)
                    if interactive:
                        print(lg)

    return transcript


def run_bootstrap(
    sandbox: Sandbox,
    *,
    compiler_source: Path,
    now: datetime,
    seed: int = 42,
    verify_program: Path | None = None,
) -> dict[str, Any]:
    """Execute a genuine 3-stage self-hosting bootstrap (Stage 0 -> Stage 1 -> Stage 2 -> Stage 3).

    - Stage 0 (Python host): compiles `selfhost/aslashc.403` -> `aslashc.banned` (Stage 1 compiler)
    - Stage 1 (`aslashc.banned` on A\\ VM): compiles `selfhost/aslashc.403` -> `aslashc_stage2.banned`
    - Stage 2 (`aslashc_stage2.banned` on A\\ VM): compiles `selfhost/aslashc.403` -> `aslashc_stage3.banned`
    - Fixed-Point Check: verifies `sha256(stage2) == sha256(stage3)`!
    - Optional Verification: uses Stage 2 to compile & execute a real `.403` program (e.g. `fibonacci.403`).
    """
    src_abs = compiler_source.resolve()
    if not src_abs.exists():
        return {"ok": False, "error": f"Self-hosted compiler source not found: {src_abs}"}

    # Ensure daily caffeine doses are recorded for deterministic bootstrap
    record_dose(sandbox, now.replace(hour=9, minute=0))
    record_dose(sandbox, now.replace(hour=20, minute=0))

    # Stage 0 -> Stage 1
    s0 = execute_file(
        src_abs,
        sandbox=sandbox,
        now=now,
        seed=seed,
        build_only=True,
        no_heisenbug=True,
        animate_progress=False,
    )
    if s0["exit_code"] != 0:
        return {"ok": False, "stage": 0, "error": "Stage-0 build failed", "diagnostics": s0["diagnostics"]}
    stage1_path = Path(s0["metrics"]["artifact"])
    stage1_sha = str(s0["metrics"]["ir_sha256"])

    # Stage 1 -> Stage 2 (A\ compiling A\!)
    s1 = execute_file(
        stage1_path,
        sandbox=sandbox,
        now=now,
        seed=seed,
        no_heisenbug=True,
        animate_progress=False,
        env={"ASLASH_SRC": str(src_abs), "ASLASH_OUT": "aslashc_stage2"},
    )
    if s1["exit_code"] != 0:
        return {"ok": False, "stage": 1, "error": "Stage-1 self-compile failed", "diagnostics": s1["diagnostics"]}
    stage2_path = sandbox.artifacts_dir / "aslashc_stage2.banned"
    _, stage2_meta = load_banned_artifact(stage2_path)
    stage2_sha = str(stage2_meta["sha256"])

    # Stage 2 -> Stage 3 (Fixed-point proof!)
    s2 = execute_file(
        stage2_path,
        sandbox=sandbox,
        now=now,
        seed=seed,
        no_heisenbug=True,
        animate_progress=False,
        env={"ASLASH_SRC": str(src_abs), "ASLASH_OUT": "aslashc_stage3"},
    )
    if s2["exit_code"] != 0:
        return {"ok": False, "stage": 2, "error": "Stage-2 self-compile failed", "diagnostics": s2["diagnostics"]}
    stage3_path = sandbox.artifacts_dir / "aslashc_stage3.banned"
    _, stage3_meta = load_banned_artifact(stage3_path)
    stage3_sha = str(stage3_meta["sha256"])

    fixed_point = stage2_sha == stage3_sha

    verify_out: list[str] = []
    if verify_program is not None and verify_program.exists():
        sv = execute_file(
            stage2_path,
            sandbox=sandbox,
            now=now,
            seed=seed,
            no_heisenbug=True,
            animate_progress=False,
            env={"ASLASH_SRC": str(verify_program.resolve()), "ASLASH_OUT": f"stage2_{verify_program.stem}"},
        )
        if sv["exit_code"] == 0:
            v_artifact = sandbox.artifacts_dir / f"stage2_{verify_program.stem}.banned"
            v_run = execute_file(
                v_artifact,
                sandbox=sandbox,
                now=now,
                seed=seed,
                no_heisenbug=True,
                animate_progress=False,
            )
            verify_out = list(v_run["output"])

    return {
        "ok": fixed_point,
        "fixed_point": fixed_point,
        "stage1_artifact": str(stage1_path),
        "stage2_artifact": str(stage2_path),
        "stage3_artifact": str(stage3_path),
        "stage1_sha256": stage1_sha,
        "stage2_sha256": stage2_sha,
        "stage3_sha256": stage3_sha,
        "stage1_elapsed_ms": s1["metrics"].get("elapsed_ms", 0.0),
        "stage2_elapsed_ms": s2["metrics"].get("elapsed_ms", 0.0),
        "verify_output": verify_out,
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="aslash",
        description="A\\ (A-Slash) — The World's Worst Programming Language.",
    )
    p.add_argument("--version", action="version", version=f"A\\ (A-Slash) {__version__} ({__codename__})")
    p.add_argument("--seed", type=int, default=None, help="Deterministic random seed")
    p.add_argument("--fake-time", default=None, help="Simulated time 'YYYY-MM-DD HH:MM'")
    p.add_argument("--fake-project-age", type=int, default=None, help="Simulated project age in days")
    p.add_argument("--demo-all", action="store_true", help="Run a safe sandboxed tour of all features & events")
    p.add_argument(
        "--mode",
        default=None,
        choices=[
            "constitutional",
            "monika",
            "cirno",
            "witch",
            "highspec",
            "teyvat",
            "tno",
            "legacy189",
            "lifelong",
            "mygo",
            "suspend",
            "homo",
        ],
        help="Force a specific mode for demos/tests",
    )
    p.add_argument("--opt", default=None, help="Optimization tier: Haiku, Sonnet, Opus, or O3")
    p.add_argument("--json-report", action="store_true", help="Emit deadpan diagnostic report as JSON")
    p.add_argument("--reset-sandbox", action="store_true", help="Wipe and reset .aslash_sandbox/")
    p.add_argument("--non-interactive", action="store_true", help="Auto-vote in interactive events (CI friendly)")
    p.add_argument("--slow", action="store_true", help="Actually sleep briefly for fake async delays")
    p.add_argument("--no-heisenbug", action="store_true", help="Ignore debugger/IDE env vars")
    p.add_argument("--chaos-index", action="store_true", help="Use `second %% 13` array indexing instead of 0.5")
    p.add_argument("--sandbox-dir", default=".", help="Workspace root containing .aslash_sandbox/")

    sub = p.add_subparsers(dest="command")

    p_run = sub.add_parser("run", help="Compile and execute a .403 / .a\\ source file or .banned IR artifact")
    p_run.add_argument("file", help="Path to source file or .banned artifact")

    p_build = sub.add_parser("build", help="Compile to an executable sandboxed .banned IR artifact")
    p_build.add_argument("file", help="Path to source file")

    sub.add_parser("repl", help="Launch interactive A\\ REPL")

    p_boot = sub.add_parser("bootstrap", help="Run genuine Stage-0 -> Stage-1 -> Stage-2 -> Stage-3 self-hosting proof")
    p_boot.add_argument(
        "--compiler",
        default="selfhost/aslashc.403",
        help="Path to self-hosted A\\ compiler source (default: selfhost/aslashc.403)",
    )
    p_boot.add_argument(
        "--verify",
        default="examples/fibonacci.403",
        help="Optional .403 program to compile & execute using the Stage-2 self-hosted compiler",
    )

    p_fmt = sub.add_parser("fmt", help="Format a .403 file (using rules hated by `aslash lint`)")
    p_fmt.add_argument("file", help="Path to source file")
    p_fmt.add_argument("--check", action="store_true", help="Exit non-zero if file is not formatted")
    p_fmt.add_argument(
        "--write-sandbox", action="store_true", help="Write formatted copy to .aslash_sandbox/workspace/"
    )

    p_lint = sub.add_parser("lint", help="Lint a .403 file (using rules hated by `aslash fmt`)")
    p_lint.add_argument("file", help="Path to source file")
    p_lint.add_argument("--fix", action="store_true", help="Output/save opposite-formatted autofix in sandbox")

    sub.add_parser("appeal", help="Appeal a simulated compiler suspension")
    sub.add_parser("disband", help="Dissolve sandbox dependency tree")

    p_alibi = sub.add_parser("alibi", help="Witch Trial alibi verification")
    p_alibi.add_argument("alibi_action", choices=["verify"], help="Action")
    p_alibi.add_argument("module", help="Module filename to verify")

    p_cry = sub.add_parser("cry", help="Blame-shifting wrappers: `cry build`, `cry run`, `cry blame`")
    p_cry.add_argument("cry_action", choices=["build", "run", "blame"], help="Sub-action")
    p_cry.add_argument("file", nargs="?", default=None, help="Optional source file")

    return p


def _print_report(report: dict[str, Any], json_report: bool) -> None:
    if json_report:
        clean = {k: v for k, v in report.items() if not k.startswith("_")}
        print(json.dumps(clean, indent=2))
        return
    printed_diags = int(report.get("_printed_diag_count", 0))
    for line in report.get("diagnostics", [])[printed_diags:]:
        print(line)
    if report.get("output") and not report.get("_streamed_stdout"):
        print("--- STDOUT ---")
        for out_line in report["output"]:
            print(out_line)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            with contextlib.suppress(Exception):
                reconf(encoding="utf-8", errors="replace")
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()
    args = parser.parse_args(_normalize_argv(raw_argv))

    sandbox = Sandbox(args.sandbox_dir)
    now = parse_fake_time(args.fake_time)
    rng = random.Random(args.seed)

    if args.reset_sandbox:
        sandbox.reset()
        msg = f"[SANDBOX] Reset {sandbox.root} cleanly."
        if args.json_report:
            print(json.dumps({"reset": True, "sandbox": str(sandbox.root)}, indent=2))
        else:
            print(msg)
        if not args.command and not args.demo_all:
            return 0

    if args.demo_all:
        run_demo_all(
            sandbox,
            seed=42 if args.seed is None else args.seed,
            non_interactive=True,
            json_report=args.json_report,
        )
        return 0

    if not args.command:
        parser.print_help()
        return 0

    if args.command in ("run", "build"):
        rep = execute_file(
            Path(args.file),
            sandbox=sandbox,
            now=now,
            seed=args.seed,
            fake_project_age=args.fake_project_age,
            mode=args.mode,
            opt=args.opt,
            build_only=(args.command == "build"),
            fast=not args.slow,
            non_interactive=args.non_interactive,
            no_heisenbug=args.no_heisenbug,
            chaos_index=args.chaos_index,
            animate_progress=False if args.json_report else None,
            stream_stdout=(args.command == "run" and not args.json_report),
        )
        _print_report(rep, args.json_report)
        return int(rep["exit_code"])

    if args.command == "repl":
        run_repl(sandbox, now=now, seed=args.seed, no_heisenbug=args.no_heisenbug)
        return 0

    if args.command == "bootstrap":
        verify_p = Path(args.verify) if args.verify else None
        res = run_bootstrap(
            sandbox,
            compiler_source=Path(args.compiler),
            now=now,
            seed=42 if args.seed is None else args.seed,
            verify_program=verify_p,
        )
        if args.json_report:
            print(json.dumps(res, indent=2))
            return 0 if res.get("ok") else 1
        if not res.get("ok"):
            print(f"[BOOTSTRAP] FAILED at stage {res.get('stage')}: {res.get('error')}")
            for d in res.get("diagnostics", []):
                print(" ", d)
            return 1
        print("=== A\\ (A-Slash) 3-STAGE SELF-HOSTING BOOTSTRAP ===")
        print(f"  Stage 0 (Python) -> Stage 1 IR : sha256={res['stage1_sha256'][:16]}...")
        print(
            f"  Stage 1 (A\\)     -> Stage 2 IR : sha256={res['stage2_sha256'][:16]}... ({res['stage1_elapsed_ms']}ms)"
        )
        print(
            f"  Stage 2 (A\\)     -> Stage 3 IR : sha256={res['stage3_sha256'][:16]}... ({res['stage2_elapsed_ms']}ms)"
        )
        print(f"  FIXED-POINT PROOF (Stage 2 == Stage 3): {res['fixed_point']} ✓")
        if res.get("verify_output"):
            print(f"  Stage-2 compiled `{args.verify}` stdout: {res['verify_output']}")
        return 0

    if args.command == "fmt":
        src_path = Path(args.file)
        original = src_path.read_text(encoding="utf-8")
        formatted = format_source(original)
        if args.check:
            if formatted != original:
                print(f"[FMT] `{src_path.name}` is not formatted (probably polluted by `aslash lint --fix`).")
                return 1
            print(f"[FMT] `{src_path.name}` conforms to Formatter dogma.")
            return 0
        if args.write_sandbox:
            dest = sandbox.assert_inside_sandbox(sandbox.workspace_dir / f"fmt_{src_path.name}")
            dest.write_text(formatted, encoding="utf-8")
            print(f"[FMT] Wrote formatted copy into sandbox: {dest}")
            print("  Tip: Enable 'format + lint --fix on save' to enjoy an infinite oscillation loop.")
        else:
            print(formatted, end="")
        return 0

    if args.command == "lint":
        src_path = Path(args.file)
        text = src_path.read_text(encoding="utf-8")
        issues = lint_source(text)
        if args.fix:
            fixed = lint_fix_source(text)
            dest = sandbox.assert_inside_sandbox(sandbox.workspace_dir / f"lintfix_{src_path.name}")
            dest.write_text(fixed, encoding="utf-8")
            print(f"[LINT] Fixed {len(issues)} formatter heresy issue(s) into sandbox copy: {dest}")
            print("  Tip: Running `aslash fmt` now will undo every single change above.")
            return 0
        if issues:
            for iss in issues:
                print(f"[LINT] {src_path.name}:{iss.line} [{iss.rule}] {iss.message}")
            return 1
        print(f"[LINT] {src_path.name} passed (until you run `aslash fmt`).")
        return 0

    if args.command == "appeal":
        res = appeal_suspension(sandbox, rng)
        if args.json_report:
            print(json.dumps(res, indent=2))
        else:
            print(res["message"])
        return 0 if res["approved"] else 1

    if args.command == "disband":
        res = trigger_disband(sandbox)
        if args.json_report:
            print(json.dumps(res, indent=2))
        else:
            print(res["message"])
        return 0

    if args.command == "alibi":
        res = verify_alibi(sandbox, args.module)
        if args.json_report:
            print(json.dumps(res, indent=2))
        else:
            print(res["message"])
        return 0 if res["verified"] else 1

    if args.command == "cry":
        if args.cry_action == "blame":
            target_path = Path(args.file) if args.file else None
            culprit = target_path.name if target_path else "unknown_commit.403"
            git_info = inspect_real_git_blame(Path.cwd(), target_path)
            print(
                f"[CRY-BLAME] Inspected git history: commit `{git_info['commit']}` by "
                f"`{git_info['author']}` ({git_info['subject']}). "
                f"Conclusion: It was definitely `{git_info['author']}`'s fault on `{culprit}`."
            )
            pool = _discover_sibling_modules(target_path) if target_path and target_path.exists() else None
            trial = run_witch_trial(
                sandbox,
                rng,
                culprit_name=culprit,
                innocent_pool=pool or None,
                non_interactive=args.non_interactive or True,
            )
            for ln in trial["lines"]:
                print(ln)
            return 0
        if not args.file:
            print("[CRY] Please pass a `.403` file to cry over.")
            return 1
        print("[CRY] Blaming previous maintainer before attempting compilation...")
        rep = execute_file(
            Path(args.file),
            sandbox=sandbox,
            now=now,
            seed=args.seed,
            fake_project_age=args.fake_project_age,
            mode=args.mode,
            opt=args.opt,
            build_only=(args.cry_action == "build"),
            fast=not args.slow,
            non_interactive=args.non_interactive,
            no_heisenbug=args.no_heisenbug,
            chaos_index=args.chaos_index,
        )
        _print_report(rep, args.json_report)
        return int(rep["exit_code"])

    return 0


if __name__ == "__main__":
    sys.exit(main())
