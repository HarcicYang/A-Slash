# `A\` (A-Slash)

> **The World's Worst Programming Language — Production-Ready™ Since 5 Minutes Ago.**

**English** | [简体中文](README.zh-CN.md) | [Language Spec](docs/LANGUAGE_SPEC.md) | [CLI & Toolchain](docs/CLI_AND_TOOLCHAIN.md)

![build: works on my machine](https://img.shields.io/badge/build-works_on_my_machine-brightgreen)
![memory safety: 0%](https://img.shields.io/badge/memory_safety-0%25_(Zero--Safety)-red)
![performance: blazingly slow](https://img.shields.io/badge/speed-blazingly_slow-orange)
![docs: TODO](https://img.shields.io/badge/docs-outdated-yellow)
![license: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-lightgrey)

---

## §0.5 Executive Summary (Please Read Twice; We Changed the Rules Halfway Through)

**`A\`** (pronounced **A-Slash**, CLI binary `aslash` because typing `A\` in your shell consumes the newline — *this is not a bug, it is our Layer-0 Skill Filter*) is the world's worst programming language and the first industrial runtime built entirely on **Garbage-Driven Development (GDD)**[¹](#footnotes).

Legacy languages such as C, Rust, and Go suffer from *excessive predictability*. Developers have grown complacent knowing that `10 < 2` is `false`, that `arr[0]` accesses the first element, and that comments are not executed in production. `A\` bravely eliminates all of these legacy bottlenecks using Python 3.12 with **zero external runtime dependencies**.

> **Legal Disclaimer (Mandatory)**: Everything destructive in `A\` (module quarantine, simulated `.git` locks, hostile repository forks, broken `-Opus` rewrites) executes **strictly inside `.aslash_sandbox/`**. Real user files and real `.git` directories are never modified, deleted, or locked. If your real repo breaks anyway, that is between you and your shell history.

---

## §1.5 Why Migrate to `A\`? (Peer-Reviewed Matrix)

| Capability | C | Rust | Go | **`A\` (Enterprise Standard)** |
| :--- | :---: | :---: | :---: | :---: |
| Memory Model | Manual | Borrow Checker | GC | **Zero-Safety + Compound-Interest Rot** |
| Null Semantics | Segfault | `Option<T>` | `nil` panic | **`PoliteNull` (`"Sorry to bother you"`)** |
| Array Indexing | `0`-based | `0`-based | `0`-based | **`0.5`-based (`arr[1]` splices neighbors in half)** |
| Type Enforcement | Weak | Strict | Static | **Strict Compile-Time Lecture → Runtime `str` Erasure** |
| Assignment / Equality | `=` / `==` | `=` / `==` | `=` / `==` | **`==` assign, `=` compare, `===` random, `====` All-Hands Sync** |
| Boolean Algebra | 2 states | 2 states | 2 states | **5 states (`true`, `false`, `maybe`, `later`, `works_on_my_machine`)** |
| Comment Execution | Skipped | Skipped | Skipped | **Executed unless prefixed with `// sorry, please ignore:`** |
| `fmt` vs `lint` | Harmonious | Harmonious | `gofmt` | **Continuous Architectural Tension (Infinite Loop)** |
| Friday ≥17:00 Builds | Allowed | Allowed | Allowed | **Declined (Work-Life Balance Compliance)** |
| Source / Artifact Ext | `.c` / `.o` | `.rs` / bin | `.go` / bin | **`.403` (or literal `.a\`) → `.banned`** |

---

## §2.5 Empirical Benchmarks (100% Real, Zero `sleep()` Cheating)

*Measured on Linux x86_64 with `rustc 1.99.1 -O`, `CPython 3.12.9`, and `A\ 0.4.03` (default fast mode, no artificial sleeps). Reproduce locally with `uv run python benchmarks/bench_vs_rust_python.py`.*

### End-to-End CLI Wall Time (median)

| Workload | Verified Output | Rust (`-O`) | Python 3.12 | **`A\` CLI (`.banned`)** | **`A\` CLI (`.403`)** | **`A\` VM-Only** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| **Hello World** | `Hello, World!` | `0.64 ms` (`1.0×`) | `11.40 ms` (`17.7×`) | `67.58 ms` (`105.1×`) | `68.78 ms` (`106.9×`) | `0.02 ms` |
| **Recursive `fib(15)`** | `610` | `0.63 ms` (`1.0×`) | `11.59 ms` (`18.5×`) | `345.95 ms` (`551.5×`) | `346.71 ms` (`552.7×`) | `273.81 ms` |
| **FizzBuzz Sum (`1..500`)** | `67198` | `0.60 ms` (`1.0×`) | `11.81 ms` (`19.8×`) | `237.50 ms` (`398.7×`) | `236.63 ms` (`397.2×`) | `167.32 ms` |

### Pure In-Process Compute (`fib(18) = 2584`, Excluding Process Startup)

| Runtime | Pure Compute Time | vs. Python 3.12 | vs. Rust (`-O`) |
| :--- | ---: | ---: | ---: |
| **Rust 1.99.1 (`-O`, `black_box`)** | **`0.0075 ms`** | `0.027×` | **`1.0×`** |
| **Python 3.12.9** | **`0.2767 ms`** | **`1.0×`** | `36.9×` |
| **`A\` (A-Slash) VM** (`16,726 ticks`) | **`1,105.5130 ms`** | **`3,995.4×` slower** | **`147,402×` slower** |
| **`A\` (`-Opus`)** | `Try again in 5 hours` | `∞` | `∞` |

> **Methodology Note**: Our slowness is **100% organic and architecturally authentic**—achieved purely by re-parsing expressions at runtime inside a Python tree-walker while performing Memory Late-Fee accounting and Proactive GC checks on every tick. To unlock `-O3`, pull on the Teyvat Optimization Banner (`160` credits/pull, `0.6%` 5-star rate, `90`-pull hard pity).

---

## §3.5 Core Language Specification (Subject to Silent Revision Without Notice)

1. **Compliance-First Syntax**:
   - Line 1 MUST be `#pragma i_accept_all_liability`. No exceptions.
   - **Praise Tax**: Every 15 lines requires a unique ≥15-character `// praise: ...` complimenting the `A\` designer. Copy-pasting compliments triggers an immediate emotional strike (`E-CODA`).
   - Simultaneous Python indentation + `{}` + `;`. When indentation depth and brace depth disagree, `A\` does not complain—it **averages them**.
   - Unapologetic `//` comments execute if they look like code. Apologize first (`// sorry, please ignore: ...`).
   - Scope depth is encoded via zero-width spaces (`\u200b`); `ALL_CAPS` identifiers are louder and override lowercase outer scopes.
2. **Expressive Punctuation & Operators**:
   - `;` emits `LackOfPassionWarning`; `!` **hoists** the statement to the top of its block; `!!!` shatters `const` immutability (for a small audit penalty); `?` hesitates (50% skip); `...` executes LIFO **after program exit**.
   - `true` and `false` are mutable globals (`true == false;` is encouraged for chaos testing).
   - Built-in `+` was removed for modularity; `import @aslash/math-add-v3;` (transitively pulls `@aslash/undefined` so your StackOverflow searches land cleanly in JavaScript threads).
3. **Enterprise Ownership, Memory Economics & Runtime Governance**:
   - Direct `const` is illegal (`PrematureImmutabilityError`). Variables begin as `let mut` and must `rebrand old -> new` into `const` (referencing `old` throws `LegacyBrandError`).
   - **`'lifelong` Ownership**: Calling `drop(x)` is unconditionally refused (`E-LIFELONG`: *"You promised we would play in a band for life!"*).
   - **Memory Late-Fee & Proactive GC**: Un-freed numbers accrue compound interest each tick (`1 -> 1.00042...`); Proactive GC wakes up under load and frees your **most-referenced** variable into `PoliteNull`.
   - **Gaslighting Autofix & Heisenbug Shield**: `A\` never emits syntax errors—it replies `"You're absolutely right!"` and silently flips an `if` condition for your safety. Attach a debugger (`DEBUG=1`, VSCode, PyCharm) and everything magically works fine.
   - **20 TPS Loop & Legacy 1.8.9 Guarantee**: Drops instructions under load; any runtime error left unfixed across 2 minor versions is promoted to a documented **Stable API**.
4. **Toolchain & Ecosystem Events**:
   - **`caffeine` Package Manager**: Versions in milligrams (`v200mg` → `v201mg` silently swaps `true`/`false`); requires morning & evening `caffeine update` doses or resolution jitters.
   - **Trust, Safety & Subculture Compliance**: Constitutional filter (`kill_process`, `master`, `slave`, `daemon`, `rm`) rewrites `return` to `refuse` with a ~255-word empathetic refusal essay; unusual indentation suspends compiler access (`aslash appeal`); `-Haiku` / `-Sonnet` / `-Opus` optimization theater; **Haruhikage** repo schism (`CRYCHIC/` vs `AveMujica/`); **JustMonika** single-file linker; **Cirno / ⑨** math (`@aslash/cirno` + `SpellCard`); **Witch Trial** blame tribunal (`aslash cry blame` / `aslash alibi verify`); **HighSpec** 45-day retirement; **TNO Yasuda Crisis** ANSI Super Event.

### A Brief Serious Note (The One Thing We Actually Respect)

Even the world's worst language has standards: `transition old -> new` (`DeadnameError` with an un-obfuscated line number) and `SOCKS=striped` (Blåhaj JIT boost) are genuine, respectful Easter eggs—not punchlines.

---

## §4.5 Quickstart (Good Luck)

Requires **`uv`** and **Python 3.12**.

```bash
# Install `aslash` and `caffeine` (zero external runtime deps)
uv sync --no-build-isolation --group dev

# Run the full 9-part sandboxed showcase
uv run aslash --demo-all --seed 42

# Emit a deadpan JSON diagnostic report
uv run aslash --demo-all --seed 42 --json-report

# Play a real ANSI-colored console 2048 game written 100% in A\ (.403)!
# Supports WASD / Arrow keys, [C] Cursed A\ Chaos Mode, [R] Restart, [Q] Quit
uv run aslash run examples/game_2048.403

# Execute real Turing-complete .403 programs & compiled `.banned` IR bytecode
uv run aslash --no-heisenbug --seed 42 run examples/fibonacci.403
uv run aslash --no-heisenbug --seed 42 run examples/fizzbuzz.403
uv run aslash --no-heisenbug --seed 42 run examples/multi_module/app.403
uv run aslash --no-heisenbug --seed 42 run examples/http_client.403
uv run aslash --no-heisenbug --seed 42 run examples/black_tea_114514.403
uv run aslash --no-heisenbug --seed 42 build examples/fibonacci.403
uv run aslash --no-heisenbug --seed 42 run .aslash_sandbox/artifacts/fibonacci.banned

# Prove genuine 3-stage self-hosting bootstrap (Stage 2 == Stage 3 SHA-256 fixed point!)
uv run aslash bootstrap

# Launch the live interactive REPL
uv run aslash --no-heisenbug repl

# Execute curated disaster .403 programs
uv run aslash --no-heisenbug --seed 42 run examples/hello_world.403
uv run aslash --no-heisenbug --seed 42 run examples/cirno_math.403
uv run aslash --no-heisenbug --seed 42 run examples/lifelong_band.403
uv run aslash --no-heisenbug --seed 42 run examples/haruhikage.403
uv run aslash --no-heisenbug --seed 42 run examples/constitutional_refusal.403
uv run aslash --no-heisenbug --seed 42 run examples/yasuda_panic.403
SOCKS=striped uv run aslash --no-heisenbug run examples/respect_and_rebrand.403

# Compiler theater, time gates & gacha
uv run aslash --fake-time "2026-12-18 17:30" build examples/hello_world.403
uv run aslash --fake-time "2026-12-21 03:30" build examples/hello_world.403
uv run aslash --fake-project-age 46 run examples/hello_world.403
uv run aslash -Opus build examples/hello_world.403
uv run aslash -O3 --seed 7 build examples/hello_world.403

# Continuous Architectural Tension (fmt vs lint) & caffeine doses
uv run aslash fmt examples/hello_world.403 --write-sandbox
uv run aslash lint examples/hello_world.403 --fix
uv run caffeine update --fake-time "2026-12-21 09:00"
uv run caffeine update --fake-time "2026-12-21 20:00"
uv run caffeine install @aslash/math-add-v3
uv run caffeine upgrade @aslash/core

# Blame shifting, appeals & sandbox reset
uv run aslash cry blame examples/hello_world.403
uv run aslash alibi verify utils_helper.403
uv run aslash appeal --seed 42
uv run aslash disband
uv run aslash --reset-sandbox
```

---

## §5.5 Migration Guide (From Rust / Python / C)

1. Delete your existing codebase.
2. Create `main.403` starting with `#pragma i_accept_all_liability`.
3. Compliment the compiler designer every 15 lines.
4. Accept responsibility for all runtime outcomes.

---

## §6.5 Frequently Asked Questions (Closed as `wontfix`)

- **Q: Why did `10 < 2` evaluate to `true`?**
  A: Working as intended. Please upgrade your mental model to String-First Architecture.
- **Q: My most-used variable turned into `"Sorry to bother you"` halfway through a loop.**
  A: That variable was monopolizing the heap. Proactive GC redistributed its memory equitably.
- **Q: `aslash fmt` and `aslash lint --fix` are locked in an infinite loop on save.**
  A: Please do not disable save-on-lint; this oscillation keeps your SSD warm.
- **Q: `-Opus` broke my working code and told me to wait 5 hours.**
  A: You're absolutely right!
- **Q: Are there any known bugs?**
  A: None. Every bug older than 2 minor versions has been promoted to a Guaranteed Stable API.

---

## §7.5 Changelog (Incomplete & Out of Order)

- **`v0.4.03`**: Minor patch. Swapped `true` and `false` in `v201mg` to combat developer complacency. Added MITNC-1.0 license.
- **`v0.4.01`**: Fixed an issue where `arr[0]` accidentally worked. Removed `0`-based indexing.
- **`v0.4.02`**: Promoted `DivideByZero` to Stable API. *(See `v0.4.03` for breaking non-fixes.)*

---

## §8.5 Verification & Editor Support

```bash
uv run pytest -v
uv run ruff check src tests
uv run ruff format --check src tests
uv run pyrefly check src tests
```

- **Zed Editor Extension**: Included in [`editors/zed-aslash/`](editors/zed-aslash/README.md) with a real Tree-sitter grammar (`tree-sitter-aslash`), `.403` syntax highlighting, symbol outline, and polite `// sorry, please ignore: ` line commenting. Install via Zed command palette → `zed: install dev extension` → select `editors/zed-aslash/`.

---

## §9.5 License

Licensed under the **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.0`).

Standard MIT permissions apply to everyone except Excluded Parties defined in Section 2 of [LICENSE](LICENSE).

---

### Footnotes

¹ *Source: Internal committee report (lost during the Yasuda Dependency Crisis).*
