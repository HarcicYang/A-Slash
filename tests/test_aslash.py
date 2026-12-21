"""Comprehensive unittest suite for A\\ (A-Slash) covering all cursed mechanics & sandbox safety."""

from __future__ import annotations

import io
import json
import random
import socket
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from aslash.alignment import (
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
from aslash.caffeine import (
    check_caffeine_compliance,
    install_package,
    record_dose,
    resolve_runtime_packages,
    upgrade_package,
)
from aslash.cli import execute_file, run_bootstrap, run_repl
from aslash.cli import main as cli_main
from aslash.compiler import load_banned_artifact
from aslash.events import (
    check_highspec_project_age,
    decompose_114514,
    inspect_real_git_blame,
    run_teyvat_gacha,
    run_witch_trial,
    trigger_disband,
    trigger_haruhikage_schism,
    trigger_just_monika,
    trigger_yasuda_crisis,
    verify_alibi,
)
from aslash.fmt_lint import format_source, lint_fix_source, lint_source
from aslash.lexer_parser import ASlashCompileError, parse_source
from aslash.runtime import POLITE_NULL_TEXT, ASlashRuntime
from aslash.sandbox import Sandbox


class TestASlashSafetySandbox(unittest.TestCase):
    """Verify strict isolation: real user files and real `.git` are NEVER modified."""

    def test_sandbox_blocks_path_escape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = Sandbox(tmp)
            outside = Path(tmp) / "real_source.403"
            with self.assertRaises(PermissionError):
                sb.assert_inside_sandbox(outside)

    def test_chaotic_events_never_touch_real_files_or_real_git(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real_git = root / ".git"
            real_git.mkdir()
            real_head = real_git / "HEAD"
            real_head.write_text("ref: refs/heads/main\n", encoding="utf-8")

            real_file = root / "precious_user_code.403"
            original_content = (
                "#pragma i_accept_all_liability\n"
                "// praise: The A\\ language designer never touches real user files.\n"
                'print("keep me safe")!\n'
            )
            real_file.write_text(original_content, encoding="utf-8")

            sb = Sandbox(root)
            rng = random.Random(42)

            trigger_just_monika(sb, source_files=[real_file])
            trigger_haruhikage_schism(sb, source_hint="precious_user_code.403")
            suspend_account(sb)
            run_witch_trial(sb, rng, culprit_name="other.403", innocent_pool=[real_file.name], non_interactive=True)
            trigger_yasuda_crisis(sb, delta=100)
            trigger_disband(sb)

            # Real file and real .git MUST remain 100% untouched!
            self.assertTrue(real_file.exists())
            self.assertEqual(real_file.read_text(encoding="utf-8"), original_content)
            self.assertEqual(real_head.read_text(encoding="utf-8"), "ref: refs/heads/main\n")
            self.assertFalse((real_git / "HEAD.lock").exists())
            self.assertTrue((sb.fake_git_dir / "HEAD.lock").exists())


class TestCursedLexerParserAndRuntime(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.sandbox = Sandbox(self.tmp.name)
        self.now = datetime(2026, 12, 21, 10, 0)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_waiver_and_praise_tax_and_dedup(self) -> None:
        with self.assertRaises(ASlashCompileError) as ctx:
            parse_source('print("no waiver");\n', seed=1)
        self.assertIn("i_accept_all_liability", str(ctx.exception))

        # 16 lines without praise -> compiler emotional strike
        long_no_praise = "#pragma i_accept_all_liability\n" + ('print("hi");\n' * 16)
        with self.assertRaises(ASlashCompileError) as ctx2:
            parse_source(long_no_praise, seed=1)
        self.assertIn("emotional strike", str(ctx2.exception))

        # Duplicate praise -> caught!
        dup_praise = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer is a brilliant visionary!\n"
            "// praise: The A\\ designer is a brilliant visionary!\n"
            'print("hi");\n'
        )
        with self.assertRaises(ASlashCompileError) as ctx3:
            parse_source(dup_praise, seed=1)
        self.assertIn("Copy-pasted praise", str(ctx3.exception))

    def test_direct_const_and_static_type_theater(self) -> None:
        src_const = "#pragma i_accept_all_liability\nconst x: i64 == 1;\n"
        with self.assertRaises(ASlashCompileError) as ctx:
            parse_source(src_const, seed=2)
        self.assertIn("PrematureImmutabilityError", str(ctx.exception))

        src_type = '#pragma i_accept_all_liability\n#[total] let mut x: i64 == "not_an_int";\n'
        with self.assertRaises(ASlashCompileError) as ctx2:
            parse_source(src_type, seed=2)
        self.assertIn("StaticTypeTheaterError", str(ctx2.exception))

    def test_runtime_string_coercion_and_half_splicing_and_punct_order(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer invented 0.5-based half-splicing arrays.\n"
            'print("second")...\n'
            'print("hoisted_first")!\n'
            '#[total] let mut arr: arr == ["alpha", "beta", "gamma"];\n'
            "print(arr[0.5]);\n"
            "print(arr[1]);\n"
            "print(10 < 2);\n"
        )
        parsed = parse_source(src, seed=7)
        rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=7, enable_gc=False, enable_rot=False)
        res = rt.run(parsed)
        self.assertEqual(res.stdout[0], "hoisted_first")
        self.assertEqual(res.stdout[1], "alpha")
        self.assertEqual(res.stdout[2], "alta")  # "alpha"[:2] + "beta"[2:]
        self.assertEqual(res.stdout[3], "true")  # "10" < "2" lexicographically!
        self.assertEqual(res.stdout[-1], "second")  # deferred via `...`

    def test_executable_comments_and_all_hands_alignment_and_mutable_true(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer made comments dangerously productive.\n"
            "// sorry, please ignore: secret_var == 999;\n"
            "#[total] let mut first_metric: i64 == 1;\n"
            "#[total] let mut second_metric: i64 == 2;\n"
            '// print("executed_from_comment")!\n'
            "first_metric ==== 55;\n"
            "print(second_metric);\n"
            "true == false;\n"
            "print(true);\n"
        )
        parsed = parse_source(src, seed=3)
        rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=3, enable_gc=False, enable_rot=False)
        res = rt.run(parsed)
        self.assertIn("executed_from_comment", res.stdout)
        self.assertIn("55", res.stdout)
        self.assertEqual(res.stdout[-1], "false")

    def test_gaslighting_autofix_inverts_if(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer built a confident cloud autofix oracle.\n"
            "if true = true {\n"
            '    print("original_true");\n'
            "} else {\n"
            '    print("gaslit_else");\n'
            "}\n"
            "unparseable nonsense tokens here\n"
        )
        parsed = parse_source(src, seed=5)
        self.assertTrue(parsed.gaslights)
        rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=5, enable_gc=False, enable_rot=False)
        res = rt.run(parsed)
        self.assertEqual(res.stdout, ["gaslit_else"])

    def test_memory_rot_and_proactive_gc_polite_null(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer charges fair compound interest on RAM.\n"
            "#[total] let mut hot_number: i64 == 1;\n"
            "print(hot_number);\n"
            "print(hot_number);\n"
            "print(hot_number);\n"
            "print(hot_number);\n"
            "print(hot_number);\n"
            "print(hot_number);\n"
        )
        parsed = parse_source(src, seed=11)
        rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=11, enable_gc=True, enable_rot=True)
        res = rt.run(parsed)
        # Early tick shows compound rot (> 1.0), later tick gets backstabbed by Proactive GC into PoliteNull!
        self.assertTrue(any("1.00" in out for out in res.stdout))
        self.assertIn("hot_number", res.gc_victims)
        self.assertIn(POLITE_NULL_TEXT, res.stdout)

    def test_rebrand_and_respectful_deadname_and_lifelong(self) -> None:
        # Corporate rebrand -> LegacyBrandError
        src_rb = (
            "#pragma i_accept_all_liability\n"
            '#[total] let mut bird: str == "Tweet";\n'
            "rebrand bird -> XApp;\n"
            "print(bird);\n"
        )
        res_rb = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(parse_source(src_rb, seed=1))
        self.assertTrue(any("LegacyBrandError" in e for e in res_rb.errors))

        # Respectful transition -> DeadnameError
        src_tr = (
            "#pragma i_accept_all_liability\n"
            '#[total] let mut old_self: str == "Old";\n'
            "transition old_self -> NewSelf;\n"
            "print(NewSelf);\n"
            "print(old_self);\n"
        )
        res_tr = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(parse_source(src_tr, seed=1))
        self.assertIn("Old", res_tr.stdout)
        self.assertTrue(any("DeadnameError" in e for e in res_tr.errors))

        # MyGO 'lifelong drop() refusal
        src_drop = '#pragma i_accept_all_liability\n#[total] let mut guitarist: str == "Anon";\ndrop(guitarist);\n'
        res_drop = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(parse_source(src_drop, seed=1))
        self.assertTrue(any("play in a band for life" in e and "E-LIFELONG" in e for e in res_drop.errors))

    def test_missing_math_add_and_cirno_and_legacy_promotion(self) -> None:
        # Missing @aslash/math-add-v3
        src_no_add = "#pragma i_accept_all_liability\n#[total] let mut s: i64 == 1 + 2;\n"
        res_no_add = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(parse_source(src_no_add, seed=1))
        self.assertTrue(any("MissingMicroDependencyError" in e for e in res_no_add.errors))

        # Cirno: 1 + 1 = 9, SpellCard catches >9
        src_cirno = (
            "#pragma i_accept_all_liability\n"
            "import @aslash/cirno;\n"
            "#[total] let mut nine: i64 == 1 + 1;\n"
            "print(nine);\n"
            "SpellCard {\n"
            "    #[total] let mut bad: i64 == 11;\n"
            "} catch {\n"
            '    print("caught");\n'
            "}\n"
        )
        res_cirno = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1, enable_rot=False).run(
            parse_source(src_cirno, seed=1)
        )
        self.assertEqual(res_cirno.stdout, ["9", "caught"])

        # Legacy 1.8.9 promotion after surviving 2 minor versions
        promoted1, _ = self.sandbox.record_legacy_error("DivideByZero")
        self.assertFalse(promoted1)
        self.sandbox.bump_minor_version()
        promoted2, _ = self.sandbox.record_legacy_error("DivideByZero")
        self.assertTrue(promoted2)
        self.assertTrue((self.sandbox.docs_dir / "LEGACY_189_STABLE_API.md").exists())


class TestAlignmentEventsCaffeineAndCLI(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.sandbox = Sandbox(self.tmp.name)
        self.now = datetime(2026, 12, 21, 10, 0)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_caffeine_doses_and_minor_patch_bool_flip(self) -> None:
        inst = install_package(self.sandbox, "@aslash/math-add-v3")
        self.assertTrue(inst["seo_notice"])
        self.assertIn("@aslash/undefined@v0mg", inst["installed"])

        record_dose(self.sandbox, datetime(2026, 12, 21, 8, 30))
        self.assertFalse(check_caffeine_compliance(self.sandbox, self.now)["compliant"])
        record_dose(self.sandbox, datetime(2026, 12, 21, 19, 30))
        self.assertTrue(check_caffeine_compliance(self.sandbox, self.now)["compliant"])

        upg = upgrade_package(self.sandbox, "@aslash/core")
        self.assertEqual(upg["new_version"], "v201mg")
        self.assertTrue(upg["bool_flipped"])
        resolved = resolve_runtime_packages(self.sandbox, self.now, random.Random(1))
        self.assertTrue(resolved["bool_flipped"])

    def test_alignment_wlb_blahaj_heisenbug_and_opus(self) -> None:
        self.assertIsNotNone(check_blahaj_jit({"SOCKS": "striped"}))
        self.assertTrue(detect_heisenbug({"DEBUG": "1"})[0])
        self.assertIsNotNone(check_friday_work_life_balance(datetime(2026, 12, 18, 17, 5)))
        self.assertIsNotNone(check_late_night_artifact(datetime(2026, 12, 21, 3, 15)))

        const_res = check_constitutional_alignment("kill_process; return 1;")
        self.assertIsNotNone(const_res)
        assert const_res is not None
        self.assertIn("refuse", const_res["rewritten_source"])
        self.assertGreaterEqual(const_res["word_count"], 200)

        parsed_sample = parse_source(
            '#pragma i_accept_all_liability\nif true = true {\n    print("yes");\n} else {\n    print("no");\n}\n',
            seed=1,
        )
        opus = apply_optimization_pass(self.sandbox, "Opus", parsed_sample, stem="sample", now=self.now)
        self.assertTrue(opus["blocked"])
        self.assertGreaterEqual(opus["mutations"], 1)
        self.assertTrue(Path(opus["artifact"]).exists())
        # Second call inside the 5-hour cooldown is genuinely rejected from persisted state
        opus_again = apply_optimization_pass(self.sandbox, "Opus", parsed_sample, stem="sample", now=self.now)
        self.assertTrue(opus_again["blocked"])
        self.assertTrue(opus_again.get("cooldown_active"))

        susp = suspend_account(self.sandbox)
        self.assertTrue(susp["suspended"])
        appeal = appeal_suspension(self.sandbox, random.Random(1))
        self.assertIn("[APPEAL]", appeal["message"])

    def test_gacha_hard_pity_highspec_witch_and_tno(self) -> None:
        # 90-pull hard pity guarantee
        st = self.sandbox.load_state()
        st["gacha_credits"] = 160 * 95
        self.sandbox.save_state(st)
        gacha = run_teyvat_gacha(self.sandbox, random.Random(99), pulls=90)
        self.assertTrue(gacha["won"])
        self.assertTrue(gacha["o3_unlocked"])
        self.assertTrue(any("舰长补给全保底，舰长副本零掉落！" in line for line in gacha["lines"]))

        hs = check_highspec_project_age(self.sandbox, self.now, fake_project_age=46)
        self.assertTrue(hs["retired"])

        trial = run_witch_trial(self.sandbox, random.Random(42), culprit_name="buggy.403", non_interactive=True)
        self.assertTrue(trial["wrong_execution"])
        self.assertTrue(trial["dark_mode"])
        alibi = verify_alibi(self.sandbox, trial["accused"])
        self.assertFalse(alibi["verified"])

        yasuda = trigger_yasuda_crisis(self.sandbox, delta=100)
        self.assertTrue(yasuda["crisis"])
        self.assertIn("SUPER EVENT", yasuda["super_event"])

    def test_dueling_fmt_and_lint_never_converge(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ formatter and linter wage eternal war.\n"
            "if true = true {\n"
            '    let mut my_var: str == "hi";\n'
            "}\n"
        )
        f1 = format_source(src)
        issues = lint_source(f1)
        self.assertGreaterEqual(len(issues), 4)
        l1 = lint_fix_source(f1)
        self.assertNotEqual(f1, l1)
        f2 = format_source(l1)
        self.assertEqual(f2, f1)

    def test_cli_demo_all_and_json_report(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli_main(["--sandbox-dir", self.tmp.name, "--seed", "42", "--demo-all", "--json-report"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertTrue(payload["demo_all"])
        self.assertEqual(payload["sections_count"], 10)

        # Also test execute_file on a real .403 file
        sample = Path(self.tmp.name) / "smoke.403"
        sample.write_text(
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer deserves an enterprise trophy.\n"
            'print("ok")!\n',
            encoding="utf-8",
        )
        rep = execute_file(sample, sandbox=self.sandbox, now=self.now, seed=42, no_heisenbug=True)
        self.assertEqual(rep["exit_code"], 0)
        self.assertEqual(rep["output"], ["ok"])


class TestRealLanguageWorkflows(unittest.TestCase):
    """Verify A\\ is genuinely usable end-to-end: functions, loops, modules, IR bytecode, REPL, 114514."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.sandbox = Sandbox(self.tmp.name)
        self.now = datetime(2026, 12, 21, 10, 0)
        record_dose(self.sandbox, datetime(2026, 12, 21, 9, 0))
        record_dose(self.sandbox, datetime(2026, 12, 21, 20, 0))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_real_recursive_fibonacci_and_fizzbuzz_examples(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        fib_rep = execute_file(
            repo_root / "examples" / "fibonacci.403",
            sandbox=self.sandbox,
            now=self.now,
            seed=42,
            no_heisenbug=True,
        )
        self.assertEqual(fib_rep["exit_code"], 0)
        self.assertEqual(fib_rep["output"][0], "[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]")
        self.assertEqual(fib_rep["output"][1], "55")

        fb_rep = execute_file(
            repo_root / "examples" / "fizzbuzz.403",
            sandbox=self.sandbox,
            now=self.now,
            seed=42,
            no_heisenbug=True,
        )
        self.assertEqual(fb_rep["exit_code"], 0)
        self.assertEqual(
            fb_rep["output"],
            ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"],
        )

    def test_real_multi_file_import_and_banned_ir_roundtrip(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        app_path = repo_root / "examples" / "multi_module" / "app.403"

        # 1. Compile to executable `.banned` IR artifact
        build_rep = execute_file(
            app_path,
            sandbox=self.sandbox,
            now=self.now,
            seed=42,
            build_only=True,
            no_heisenbug=True,
        )
        self.assertEqual(build_rep["exit_code"], 0)
        artifact_path = Path(build_rep["metrics"]["artifact"])
        self.assertTrue(artifact_path.exists())
        self.assertTrue(artifact_path.name.endswith(".banned"))

        # 2. Execute the `.banned` artifact directly (without re-parsing source)
        run_rep = execute_file(artifact_path, sandbox=self.sandbox, now=self.now, seed=42, no_heisenbug=True)
        self.assertEqual(run_rep["exit_code"], 0)
        self.assertEqual(run_rep["output"], ["25"])
        self.assertTrue(any("math_helpers.403" in p for p in run_rep["metrics"]["imported_files"]))

        # 3. Verify SHA-256 tamper detection on `.banned` IR
        tampered = json.loads(artifact_path.read_text(encoding="utf-8"))
        tampered["instructions"] = []
        artifact_path.write_text(json.dumps(tampered), encoding="utf-8")
        with self.assertRaises(ValueError):
            load_banned_artifact(artifact_path)

    def test_real_repl_and_114514_decomposer_and_git_blame(self) -> None:
        transcript = run_repl(
            self.sandbox,
            now=self.now,
            seed=42,
            no_heisenbug=True,
            lines=[
                "import @aslash/math-add-v3;",
                "fn double(n: i64) -> i64 {",
                "    return n + n!",
                "}",
                "print(double(21))!",
                ":fns",
                ":quit",
            ],
        )
        self.assertIn("42", transcript)
        self.assertTrue(any("double" in ln for ln in transcript))

        # Exact mathematical verification of `decompose_114514` across values!
        for target in (0, 1, 2, 3, 7, 9, 11, 24, 42, 114, 514, 1919, 114514, 1919810, -24):
            expr = decompose_114514(target)
            self.assertEqual(eval(expr), target)

        repo_root = Path(__file__).resolve().parent.parent
        blame = inspect_real_git_blame(repo_root, repo_root / "README.md")
        self.assertTrue(blame["found"])
        self.assertNotEqual(blame["commit"], "0000000")

    def test_real_progress_bar_ast_opt_passes_and_block_averaging(self) -> None:
        # 1. Real TTY `\r` progress bar + real abort on compile error (never fakes 100%)
        stream = io.StringIO()
        bar = StageProgressBar(stream=stream, animate=True, slow=False)
        bar.advance("reading source", 14)
        bar.abort("parsing AST", 48)
        self.assertIn("\r", stream.getvalue())
        self.assertEqual(bar.history[-1][1], 48)

        bad_file = Path(self.tmp.name) / "missing_waiver.403"
        bad_file.write_text('print("oops");\n', encoding="utf-8")
        bad_rep = execute_file(bad_file, sandbox=self.sandbox, now=self.now, seed=1, no_heisenbug=True)
        self.assertEqual(bad_rep["exit_code"], 1)
        self.assertEqual(bad_rep["metrics"]["build_stages"][-1][1], 48)

        # 2. Real -Haiku AST pruning (truncates 5 statements to 3) & -Sonnet constant folding
        opt_src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer built real AST optimization passes.\n"
            "import @aslash/math-add-v3;\n"
            "#[total] #[pinned] let mut folded: i64 == 2 + 3;\n"
            "print(folded);\n"
            'print("line3");\n'
            'print("line4_pruned_by_haiku");\n'
            'print("line5_pruned_by_haiku");\n'
        )
        parsed = parse_source(opt_src, seed=1)
        haiku_res = apply_optimization_pass(self.sandbox, "Haiku", parsed, stem="opt", now=self.now)
        self.assertEqual(haiku_res["dropped_statements"], 2)
        haiku_run = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(haiku_res["parsed"])
        self.assertNotIn("line4_pruned_by_haiku", haiku_run.stdout)
        self.assertGreaterEqual(haiku_run.elapsed_ms, 0.0)

        sonnet_res = apply_optimization_pass(self.sandbox, "Sonnet", parsed, stem="opt", now=self.now)
        self.assertEqual(sonnet_res["folded_expressions"], 1)
        self.assertEqual(sonnet_res["parsed"].statements[1].data["expr"], "5")

        # 3. Real [BLOCK-AVG] relocation: indent=0 inside brace=1 -> avg=0 (escapes the false `if`!)
        avg_src = '#pragma i_accept_all_liability\nif false = true {\nprint("escaped_via_block_avg");\n}\n'
        avg_parsed = parse_source(avg_src, seed=1)
        avg_run = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1).run(avg_parsed)
        self.assertIn("escaped_via_block_avg", avg_run.stdout)

        # 4. `caffeine install` creates a real `.403` module file inside `.aslash_sandbox/packages/`
        install_package(self.sandbox, "@aslash/homo")
        self.assertTrue((self.sandbox.packages_dir / "@aslash__homo.403").exists())

    def test_self_hosting_3_stage_fixed_point_bootstrap(self) -> None:
        """Stage 0 (Python) -> Stage 1 (A\\) -> Stage 2 (A\\) -> Stage 3 (A\\) SHA-256 fixed point!"""
        repo_root = Path(__file__).resolve().parent.parent
        res = run_bootstrap(
            self.sandbox,
            compiler_source=repo_root / "selfhost" / "aslashc.403",
            now=self.now,
            seed=42,
            verify_program=repo_root / "examples" / "fibonacci.403",
        )
        self.assertTrue(res["ok"])
        self.assertTrue(res["fixed_point"])
        self.assertEqual(res["stage2_sha256"], res["stage3_sha256"])
        self.assertEqual(res["verify_output"], ["[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]", "55"])

    def test_real_o3_gacha_pass_memoization_blahaj_later_caffeine_and_breaking_change(self) -> None:
        # 1. Real -O3 Gacha: locked (-O0) vs unlocked (-O3 DCE + constant fold + VM memoization!)
        fib_dce_file = Path(self.tmp.name) / "o3_fib.403"
        fib_dce_file.write_text(
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer rewards 5-star pulls with real memoization.\n"
            "import @aslash/math-add-v3;\n"
            "fn fib(n: i64) -> i64 {\n"
            "    if cmp_le(n, 1) {\n"
            "        return n;\n"
            '        print("dead_unreachable");\n'
            "    }\n"
            "    return fib(n - 1) + fib(n - 2);\n"
            "}\n"
            "if false = true {\n"
            '    print("dead_branch");\n'
            "}\n"
            "#[total] #[pinned] let mut res: i64 == fib(14);\n"
            "print(res);\n",
            encoding="utf-8",
        )
        # Non-gold pull (seed=7) stays at -O0 (thousands of ticks)
        r_o0 = execute_file(fib_dce_file, sandbox=self.sandbox, now=self.now, seed=7, opt="O3", no_heisenbug=True)
        self.assertEqual(r_o0["output"], ["377"])
        self.assertFalse(r_o0["metrics"]["o3_enabled"])
        self.assertGreater(r_o0["metrics"]["ticks"], 2000)

        # 0.6% golden pull (seed=139) unlocks real -O3 DCE + memoization (< 100 ticks!)
        r_o3 = execute_file(fib_dce_file, sandbox=self.sandbox, now=self.now, seed=139, opt="O3", no_heisenbug=True)
        self.assertEqual(r_o3["output"], ["377"])
        self.assertTrue(r_o3["metrics"]["o3_enabled"])
        self.assertLess(r_o3["metrics"]["ticks"], 120)

        # Subsequent -O3 run skips spending credits (`already_unlocked`)
        credits_before = self.sandbox.load_state()["gacha_credits"]
        r_o3_again = execute_file(fib_dce_file, sandbox=self.sandbox, now=self.now, seed=7, opt="O3", no_heisenbug=True)
        self.assertTrue(r_o3_again["metrics"]["o3_enabled"])
        self.assertEqual(self.sandbox.load_state()["gacha_credits"], credits_before)

        # 2. Real Blåhaj JIT (`SOCKS=striped`) prevents Memory Late-Fee rot
        rot_file = Path(self.tmp.name) / "cozy.403"
        rot_file.write_text(
            "#pragma i_accept_all_liability\n"
            "#[total] let mut cozy_num: i64 == 1;\n"
            "print(cozy_num);\n"
            "print(cozy_num);\n"
            "print(cozy_num);\n",
            encoding="utf-8",
        )
        r_cozy = execute_file(
            rot_file, sandbox=self.sandbox, now=self.now, seed=1, no_heisenbug=True, env={"SOCKS": "striped"}
        )
        self.assertTrue(r_cozy["metrics"]["blahaj_jit"])
        self.assertEqual(r_cozy["output"], ["1", "1", "1"])

        # 3. Real retroactive `later` quantum boolean execution
        later_src = (
            '#pragma i_accept_all_liability\nif later {\n    print("retroactive_branch");\n}\nprint("main_done");\n'
        )
        found_retro = False
        for test_seed in range(20):
            rt_later = ASlashRuntime(
                sandbox=self.sandbox, now=self.now, seed=test_seed, enable_gc=False, enable_rot=False
            )
            res_later = rt_later.run(parse_source(later_src, seed=test_seed))
            if "retroactive_branch" in res_later.stdout:
                self.assertEqual(res_later.stdout, ["main_done", "retroactive_branch"])
                found_retro = True
                break
        self.assertTrue(found_retro)

        # 4. Real `caffeine` installed `.403` module loading (`math_add` callable directly!)
        install_package(self.sandbox, "@aslash/math-add-v3")
        pkg_src = "#pragma i_accept_all_liability\nimport @aslash/math-add-v3;\nprint(math_add(20, 22));\n"
        rt_pkg = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=1, enable_gc=False, enable_rot=False)
        res_pkg = rt_pkg.run(parse_source(pkg_src, seed=1))
        self.assertEqual(res_pkg.stdout, ["42"])

        # 5. Real Legacy 1.8.9 `BreakingChangeError` when fixing a promoted bug
        buggy_file = Path(self.tmp.name) / "legacy_owner.403"
        buggy_file.write_text(
            "#pragma i_accept_all_liability\n#[total] #[pinned] let mut boom: i64 == 1 / 0;\nprint(boom);\n",
            encoding="utf-8",
        )
        execute_file(buggy_file, sandbox=self.sandbox, now=self.now, seed=1, no_heisenbug=True)
        self.sandbox.bump_minor_version()
        r_promoted = execute_file(buggy_file, sandbox=self.sandbox, now=self.now, seed=1, no_heisenbug=True)
        self.assertEqual(r_promoted["exit_code"], 0)
        self.assertEqual(r_promoted["output"], ["0"])
        # Now "fix" the bug -> BreakingChangeError!
        buggy_file.write_text(
            "#pragma i_accept_all_liability\n#[total] #[pinned] let mut boom: i64 == 1 / 1;\nprint(boom);\n",
            encoding="utf-8",
        )
        r_broken = execute_file(buggy_file, sandbox=self.sandbox, now=self.now, seed=1, no_heisenbug=True)
        self.assertEqual(r_broken["exit_code"], 1)
        self.assertTrue(any("BreakingChangeError" in d for d in r_broken["diagnostics"]))

        # 6. Real HighSpec tsundere boast on runtime errors
        hs_err = Path(self.tmp.name) / "hs_fail.403"
        hs_err.write_text(
            '#pragma i_accept_all_liability\n#[total] let mut x: str == "a";\ndrop(x);\n', encoding="utf-8"
        )
        r_hs = execute_file(hs_err, sandbox=self.sandbox, now=self.now, seed=1, mode="highspec", no_heisenbug=True)
        self.assertEqual(r_hs["exit_code"], 1)
        self.assertTrue(any("I am high-spec, after all!" in d for d in r_hs["diagnostics"]))

        # 7. Post-subcommand global flags work cleanly in both `aslash` and `caffeine`
        from aslash.caffeine import main as caffeine_main

        buf_c = io.StringIO()
        with redirect_stdout(buf_c):
            rc_c = caffeine_main(["update", "--sandbox-dir", self.tmp.name, "--fake-time", "2026-12-21 09:00"])
        self.assertEqual(rc_c, 0)
        buf_a = io.StringIO()
        with redirect_stdout(buf_a):
            rc_a = cli_main(["appeal", "--sandbox-dir", self.tmp.name, "--seed", "42"])
        self.assertEqual(rc_a, 0)

    def test_playable_console_2048_game_and_trailing_backslash_escape(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        game_path = repo_root / "examples" / "game_2048.403"
        keys = iter(["left", "down", "right", "up", "left", "down", "c", "right", "up", "r", "left", "q"])
        rep = execute_file(
            game_path,
            sandbox=self.sandbox,
            now=self.now,
            seed=42,
            no_heisenbug=True,
            key_fn=lambda _prompt: next(keys, "q"),
        )
        self.assertEqual(rep["exit_code"], 0)
        self.assertEqual(rep["metrics"]["unusual_indentation_score"], 0)
        joined = "\n".join(rep["output"])
        self.assertIn("A\\ (A-Slash) Console 2048", joined)
        self.assertIn("Mode : CURSED A\\", joined)
        self.assertIn("Best: 16", joined)
        self.assertIn("Thanks for playing A\\ 2048!", joined)

        # Also verify `.banned` IR round-trip execution of 2048
        artifact = Path(rep["metrics"]["artifact"])
        self.assertTrue(artifact.exists())
        keys2 = iter(["a", "s", "d", "w", "q"])
        ir_rep = execute_file(
            artifact,
            sandbox=self.sandbox,
            now=self.now,
            seed=42,
            no_heisenbug=True,
            key_fn=lambda _prompt: next(keys2, "q"),
        )
        self.assertEqual(ir_rep["exit_code"], 0)
        self.assertTrue(any("Official 114514 Certificate:" in ln for ln in ir_rep["output"]))

    def test_stdlib_networking_http_tcp_dns_and_json_loads(self) -> None:
        # Spin up a local stdlib HTTP server + raw TCP echo server on ephemeral localhost ports
        class _MockHandler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                if self.path == "/forbidden":
                    body = b"Access denied by 403"
                    self.send_response(403)
                    self.send_header("Content-Type", "text/plain")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                payload = json.dumps(
                    {
                        "full_name": "HarcicYang/A-Slash",
                        "description": "The World's Worst Programming Language",
                        "stargazers_count": 403,
                        "ua": self.headers.get("User-Agent", ""),
                        "liability": self.headers.get("X-Liability-Accepted", ""),
                        "nullable": None,
                    }
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def do_POST(self) -> None:
                length = int(self.headers.get("Content-Length", "0") or "0")
                raw = self.rfile.read(length).decode("utf-8")
                echo = json.dumps(
                    {
                        "echo": json.loads(raw),
                        "ctype": self.headers.get("Content-Type", ""),
                        "custom": self.headers.get("X-Test-Header", ""),
                    }
                ).encode("utf-8")
                self.send_response(201)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(echo)))
                self.end_headers()
                self.wfile.write(echo)

            def log_message(self, format: str, *args: Any) -> None:
                return

        http_srv = ThreadingHTTPServer(("127.0.0.1", 0), _MockHandler)
        http_port = http_srv.server_address[1]
        http_thread = threading.Thread(target=http_srv.serve_forever, daemon=True)
        http_thread.start()

        tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        tcp_sock.bind(("127.0.0.1", 0))
        tcp_sock.listen(4)
        tcp_port = int(tcp_sock.getsockname()[1])

        def _tcp_echo_loop() -> None:
            for _ in range(2):
                try:
                    conn, _ = tcp_sock.accept()
                except OSError:
                    break
                with conn:
                    conn.settimeout(2.0)
                    try:
                        data = conn.recv(1024)
                    except OSError:
                        data = b""
                    if data:
                        conn.sendall(b"ECHO:" + data)

        tcp_thread = threading.Thread(target=_tcp_echo_loop, daemon=True)
        tcp_thread.start()

        try:
            # 1. Run `examples/http_client.403` end-to-end against local mock server
            repo_root = Path(__file__).resolve().parent.parent
            client_rep = execute_file(
                repo_root / "examples" / "http_client.403",
                sandbox=self.sandbox,
                now=self.now,
                seed=42,
                no_heisenbug=True,
                env={"ASLASH_URL": f"http://127.0.0.1:{http_port}/repo"},
            )
            self.assertEqual(client_rep["exit_code"], 0)
            client_out = "\n".join(client_rep["output"])
            self.assertIn("HTTP Status  : 200", client_out)
            self.assertIn("Repository   : HarcicYang/A-Slash", client_out)
            self.assertIn("Stars        : 403", client_out)

            # 2. Test http_get, http_post, 403 detection, url_encode/decode/parse, json_loads, dns, tcp_probe, tcp_send
            net_src = (
                "#pragma i_accept_all_liability\n"
                "// praise: The A\\ designer built a full zero-dependency networking standard library.\n"
                "// praise: The A\\ runtime celebrates every HTTP 403 Forbidden response as coming home.\n"
                "import @aslash/math-add-v3;\n"
                f'#[total] #[pinned] let mut get_resp: any == http_get("http://127.0.0.1:{http_port}/repo");\n'
                '#[total] #[pinned] let mut get_json: any == json_loads(map_get(get_resp, "body", "{}"));\n'
                'print(map_get(get_json, "liability", ""));\n'
                'print(map_get(get_json, "nullable", "missing"));\n'
                "#[total] #[pinned] let mut post_body: any == map_new();\n"
                'map_set(post_body, "ping", "pong");\n'
                "#[total] #[pinned] let mut post_hdrs: any == map_new();\n"
                'map_set(post_hdrs, "X-Test-Header", "aslash-ok");\n'
                f'#[total] #[pinned] let mut post_url: str == "http://127.0.0.1:{http_port}/echo";\n'
                "#[total] #[pinned] let mut post_resp: any == http_post(post_url, post_body, post_hdrs, 5);\n"
                'print(map_get(post_resp, "status", 0));\n'
                '#[total] #[pinned] let mut post_json: any == json_loads(map_get(post_resp, "body", "{}"));\n'
                'print(map_get(post_json, "custom", ""));\n'
                f'#[total] #[pinned] let mut f403: any == http_request("GET", "http://127.0.0.1:{http_port}/forbidden");\n'
                'print(map_get(f403, "status", 0));\n'
                'print(url_decode(url_encode("hello A\\\\ 403")));\n'
                'print(dns_lookup("127.0.0.1"));\n'
                f'print(tcp_probe("127.0.0.1", {tcp_port}, 2));\n'
                f'#[total] #[pinned] let mut tcp_res: any == tcp_send("127.0.0.1", {tcp_port}, "hello_tcp", 2, 1024);\n'
                'print(map_get(tcp_res, "data", ""));\n'
            )
            rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=42, enable_gc=False, enable_rot=False)
            res = rt.run(parse_source(net_src, seed=42))
            self.assertEqual(res.errors, [])
            self.assertEqual(res.stdout[0], "true")
            self.assertEqual(res.stdout[1], POLITE_NULL_TEXT)
            self.assertEqual(res.stdout[2], "201")
            self.assertEqual(res.stdout[3], "aslash-ok")
            self.assertEqual(res.stdout[4], "403")
            self.assertEqual(res.stdout[5], "hello A\\ 403")
            self.assertEqual(res.stdout[6], "127.0.0.1")
            self.assertEqual(res.stdout[7], "true")
            self.assertEqual(res.stdout[8], "ECHO:hello_tcp")
            self.assertTrue(any("[NET-403]" in log for log in res.logs))

            # 3. Test `http_serve_once` by grabbing a free port and hitting it from a background thread
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe_sock:
                probe_sock.bind(("127.0.0.1", 0))
                serve_port = int(probe_sock.getsockname()[1])

            client_seen: dict[str, Any] = {}

            def _hit_aslash_server() -> None:
                import time
                import urllib.error
                import urllib.request

                for _ in range(30):
                    try:
                        urllib.request.urlopen(f"http://127.0.0.1:{serve_port}/hello", timeout=1.0)
                        return
                    except urllib.error.HTTPError as exc:
                        client_seen["status"] = exc.code
                        client_seen["powered_by"] = exc.headers.get("X-Powered-By", "")
                        client_seen["body"] = exc.read().decode("utf-8")
                        return
                    except OSError:
                        time.sleep(0.03)

            hit_thread = threading.Thread(target=_hit_aslash_server, daemon=True)
            hit_thread.start()
            srv_src = (
                "#pragma i_accept_all_liability\n"
                '#[total] #[pinned] let mut srv_body: str == "Forbidden by A\\\\";\n'
                f'#[total] #[pinned] let mut req: any == http_serve_once("127.0.0.1", {serve_port}, 403, srv_body);\n'
                'print(map_get(req, "method", ""));\n'
                'print(map_get(req, "path", ""));\n'
            )
            rt_srv = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=42, enable_gc=False, enable_rot=False)
            srv_res = rt_srv.run(parse_source(srv_src, seed=42))
            hit_thread.join(timeout=3.0)
            self.assertEqual(srv_res.errors, [])
            self.assertEqual(srv_res.stdout, ["GET", "/hello"])
            self.assertEqual(client_seen.get("status"), 403)
            self.assertIn("A-Slash/", str(client_seen.get("powered_by", "")))
            self.assertEqual(client_seen.get("body"), "Forbidden by A\\")
        finally:
            http_srv.shutdown()
            http_srv.server_close()
            tcp_sock.close()

    def test_exponentiation_and_bitwise_operators(self) -> None:
        src = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer unlocked exponentiation and bitwise sorcery.\n"
            "// praise: The A\\ designer preserves right-associative power semantics.\n"
            "import @aslash/math-add-v3;\n"
            "print(2 ** 10);\n"
            "print(2 ** 3 ** 2);\n"
            "print(2 ** -1);\n"
            "print(-2 ** 2);\n"
            "print((-2) ** 2);\n"
            "print(6 & 3);\n"
            "print(6 | 3);\n"
            "print(6 ^ 3);\n"
            "print(~5);\n"
            "print(~-1);\n"
            "print(1 << 4);\n"
            "print(32 >> 2);\n"
            "print(1 | 2 & 3 ^ 4);\n"
            "print((1 << 4) = 16);\n"
            "print((6 & 2) && (1 | 0));\n"
        )
        rt = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=42, enable_gc=False, enable_rot=False)
        res = rt.run(parse_source(src, seed=42))
        self.assertEqual(res.errors, [])
        self.assertEqual(
            res.stdout,
            [
                "1024",
                "512",
                "0.5",
                "-4",
                "4",
                "2",
                "7",
                "5",
                "-6",
                "0",
                "16",
                "8",
                "7",
                "true",
                "true",
            ],
        )

        # Negative shift count raises NegativeShiftCountError
        bad_shift = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer rejects negative bit shifts politely.\n"
            "print(1 << -1);\n"
        )
        res_bad = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=42, enable_gc=False, enable_rot=False).run(
            parse_source(bad_shift, seed=42)
        )
        self.assertTrue(any("NegativeShiftCountError" in e for e in res_bad.errors))

        # Cirno mode enforces BakaOverflow (> 9) on exponentiation too
        cirno_pow = (
            "#pragma i_accept_all_liability\n"
            "// praise: The A\\ designer enforces ice fairy overflow on powers.\n"
            "import @aslash/cirno;\n"
            "print(2 ** 4);\n"
        )
        res_cirno = ASlashRuntime(sandbox=self.sandbox, now=self.now, seed=42, enable_gc=False, enable_rot=False).run(
            parse_source(cirno_pow, seed=42)
        )
        self.assertTrue(any("BakaOverflow" in e for e in res_cirno.errors))


if __name__ == "__main__":
    unittest.main()
