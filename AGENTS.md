# AGENTS.md — Contributor & Coding Agent Guide for `A\` (A-Slash)

This file defines the architecture, invariants, and development workflows for humans and AI coding agents working on **`A\` (A-Slash)**.

---

## 1. Core Design Philosophy

1. **Terrible, Never Fake**: `A\` is intentionally hostile, bureaucratic, and cursed by design—**but it must be a genuinely real, Turing-complete programming language and toolchain**. Never replace real compiler passes, AST transformations, IR execution, timing, or progress reporting with hardcoded cosmetic print stubs.
2. **Absolute Sandbox Safety (Hard Invariant)**:
   - All destructive, stateful, or chaotic operations (quarantine, simulated `.git` locks, hostile repo forks, `-Opus` broken artifacts, dependency wipes, `.banned` IR outputs, `state.json`) **MUST occur strictly inside `.aslash_sandbox/`**.
   - Every destructive write/delete MUST pass through `Sandbox.assert_inside_sandbox()`.
   - **NEVER** modify, delete, or lock real user source files or a real `.git` directory.
3. **Zero External Runtime Dependencies**:
   - `dependencies = []` in `pyproject.toml`. All runtime, compiler, REPL, package manager, and build-backend code MUST use **Python 3.12+ standard library only**.
   - Dev tools (`pytest`, `ruff`, `pyrefly`) live strictly in `[dependency-groups].dev`.
4. **Respectful Boundaries**:
   - `transition old -> new` (`DeadnameError` with un-obfuscated line number) and `SOCKS=striped` (Blåhaj JIT boost) are deliberately respectful Easter eggs (*The One Thing We Actually Respect*). Never frame marginalized identities as "bad features" or punchlines.
   - Keep corporate/tech/anime/game jokes strictly within playful software-engineering and subculture bounds.
5. **Default Project Language**:
   - All source code, CLI diagnostics, error messages, examples, and tests default to **English**.
   - User-facing documentation is maintained **bilingually** (English + Simplified Chinese `*.zh-CN.md`).

---

## 2. Repository Map

```text
pyproject.toml                      # uv + Python 3.12, zero runtime deps, ruff/pyrefly config, MITNC-1.0
LICENSE                             # MIT + NO CLAUDE License (LicenseRef-MITNC-1.0)
README.md / README.zh-CN.md         # Deadpan enterprise-whitepaper parody front pages
docs/
  LANGUAGE_SPEC.md / .zh-CN.md      # Complete language manual & survival guide
  CLI_AND_TOOLCHAIN.md / .zh-CN.md  # CLI, caffeine, .banned IR, sandbox & bootstrap reference
_build_backend/aslash_build.py      # Zero-dependency PEP 517 / PEP 660 editable wheel backend
selfhost/aslashc.403                # Genuine pure-.403 self-hosted compiler (Stage 0 -> 1 -> 2 -> 3)
src/aslash/
  cli.py                            # `aslash` CLI (run/build/repl/bootstrap/fmt/lint/appeal/disband/alibi/cry)
  compiler.py                       # `.banned` (`aslash-ir-v1`) IR compiler, serializer & SHA-256 verifier
  lexer_parser.py                   # Waiver, Praise Tax, executable comments, block averaging, AST, gaslighting
  runtime.py                        # Turing-complete VM, call stack, stdlib, string erasure, rot, GC, PoliteNull
  net.py                            # Zero-dep networking & JSON stdlib (HTTP client/server, URL, DNS, TCP)
  alignment.py                      # StageProgressBar, real -Haiku/-Sonnet/-Opus AST passes, WLB, Constitutional
  events.py                         # Haruhikage, JustMonika, Witch Trial, HighSpec, Teyvat, TNO, 114514, git blame
  caffeine.py                       # `caffeine` dosage-versioned package manager (v200mg -> v201mg bool flip)
  fmt_lint.py                       # Nested-block formatter & linter with mathematically dual opposite rules
  sandbox.py                        # `.aslash_sandbox/` isolation & `state.json` persistence
examples/                           # Runnable `.403` demos + `multi_module/` real multi-file project
tests/test_aslash.py                # Unit, integration, sandbox-safety & 3-stage bootstrap tests
```

---

## 3. Critical Invariants to Preserve

- **3-Stage Self-Hosting Fixed Point**: Whenever you change `.403` syntax, AST node shapes, or `aslash-ir-v1` fields in `lexer_parser.py` / `compiler.py`, you MUST update `selfhost/aslashc.403` accordingly and verify `uv run aslash bootstrap` passes `Stage 2 == Stage 3` SHA-256 equality!
- **Praise Tax on `selfhost/aslashc.403`**: If you add lines to `selfhost/aslashc.403`, ensure it maintains at least `total_lines // 15` unique `// praise: ...` comments (≥15 chars mentioning A\/designer) so it continues to pass both Stage-0 and its own self-hosted Praise Tax check.
- **Dueling `fmt` vs `lint`**: `fmt` (4 spaces, `'`, `;`, `snake_case`, top praise) and `lint --fix` (3 spaces, `"`, `!`, `camelCase`, bottom praise) must remain exact duals (`fmt(lint_fix(fmt(x))) == fmt(x)`).
- **Artifact Extension**: Source files use `.403` (or literal `.a\`); compiled IR artifacts use `.banned`.

---

## 4. Development & Verification Commands

Run all verification checks before committing:

```bash
# Sync Python 3.12 dev environment
uv sync --no-build-isolation --group dev

# Lint, format check, static type check, and full test suite (includes 3-stage bootstrap!)
uv run ruff check src tests
uv run ruff format --check src tests
uv run pyrefly check src tests
uv run pytest -v

# Standalone end-to-end checks
uv run aslash --demo-all --seed 42
uv run aslash bootstrap
uv run aslash --reset-sandbox
```

- **Code style**: Python 3.12+, `line-length = 120`, `ruff` rules `["E", "F", "W", "I", "UP", "B", "SIM", "RUF"]`, clean `pyrefly` typing (0 errors, 0 warnings).
- **Commits**: Keep `.aslash_sandbox/` untracked (`.gitignore`), never commit `.idea/` or `.venv/`, and sign commits with GPG when supported in the environment.
