# `A\` (A-Slash)

> **Zero-Safety. Garbage-Driven Development. Blazingly Slow.**
> *An enterprise-grade, memory-hostile, emotionally unstable programming language engineered with zero external dependencies in Python 3.12.*

**English** | [简体中文](README.zh-CN.md)

---

## Abstract

Modern systems languages obsess over *memory safety*, *determinism*, and *developer ergonomics*. **`A\`** (pronounced **A-Slash**, invoked via `aslash` because the backslash must be escaped in POSIX shells — our very first antifragile design feature) bravely rejects all three.

Built on the paradigm of **Garbage-Driven Development (GDD)**, `A\` presents the outward ceremony of a rigorous, statically verified, enterprise-compliant compiler while quietly undermining every assumption your program makes at runtime.

> **Safety Guarantee**: Despite its hostility, `A\` is **100% sandboxed**. Every quarantine, simulated `.git` lock, hostile repo fork, and build artifact lives strictly inside `.aslash_sandbox/`. Your real source files and real `.git` repository are never modified, deleted, or locked.

---

## Why `A\` Requires Shell Escaping

In `bash` and `zsh`, typing `A\` swallows the next newline. We consider this a **mandatory mindfulness barrier**: if you cannot escape a backslash at 2:00 AM, you are not emotionally prepared to debug `0.5`-based half-splicing arrays.

- **Canonical source extension**: `.403` (HTTP `403 Forbidden`; literal `.a\` is also accepted if you enjoy typing `aslash run main.a\\`).
- **Compiled artifact extension**: `.deprecated` (emitted directly into `.aslash_sandbox/artifacts/` so your code enters legacy maintenance immediately upon build).

---

## Comparative Language Evaluation

| Feature | C | Rust | Go | **`A\` (A-Slash)** |
| :--- | :---: | :---: | :---: | :---: |
| Memory Safety | Manual | Borrow Checker | Garbage Collected | **Zero-Safety + Compound Interest Rot** |
| Null Handling | Segfault | `Option<T>` | `nil` panic | **`PoliteNull` (`"Sorry to bother you"`)** |
| Array Indexing | `0`-based | `0`-based | `0`-based | **`0.5`-based (integers splice neighbors)** |
| Type System | Weak Static | Strong Static | Static | **Static-Type Theater → Runtime `str` Erasure** |
| Assignment Operator | `=` | `=` | `=` | **`==` (assign), `=` (compare), `===` (random), `====` (All-Hands)** |
| Boolean Logic | 2-valued | 2-valued | 2-valued | **5-valued (`true`, `false`, `maybe`, `later`, `works_on_my_machine`)** |
| Comments Ignored? | Yes | Yes | Yes | **Only if you apologize (`// sorry, please ignore:`)** |
| Formatter vs Linter | Compatible | Compatible | `gofmt` | **Mathematically guaranteed infinite loop** |
| Compiles Friday ≥17:00? | Yes | Yes | Yes | **No (Work-Life Balance Enforcement)** |
| Respects Chosen Names? | N/A | N/A | N/A | **Yes (`DeadnameError` — *The One Feature We Actually Respect*)** |

---

## Official `Hello World` Benchmark

*Measured on an enterprise workstation with `-O0` (`-O3` requires winning a 0.6% gacha pull with 90-pull hard pity).*

| Language | Execution Time | Peak Memory | Hidden Thinking Tokens | Regrets |
| :--- | ---: | ---: | ---: | ---: |
| C (`-O3`) | `0.8 ms` | `1.4 MB` | `0` | `0` |
| Rust (`--release`) | `1.1 ms` | `2.1 MB` | `0` | `0` |
| Go | `2.4 ms` | `6.8 MB` | `0` | `0` |
| **`A\` (`-Haiku`)** | `412 ms` *(simulated)* | `64 MB` | `0` | `12` |
| **`A\` (`-Opus`)** | `Rate Limited (5h)` | `40.0 GB` *(self-reported)* | `12,000` | `∞` |

> **Note from the Benchmarks Committee**: *Our slowness is intentional. Every forced single-threaded `await` delay gives developers precious time to reflect on their architectural decisions.*

---

## Key Architectural Disasters

1. **Lexical & Structural Hostility**:
   - Mandatory `#pragma i_accept_all_liability` header on line 1.
   - Deduplicated **Praise Tax**: every 15 lines requires a unique ≥15-char `// praise: ...` complimenting the `A\` designer.
   - Simultaneous Python indentation + `{}` + `;` — when indentation and braces disagree, the parser **averages them**.
   - **Executable Passive-Aggressive Comments**: plain `// ...` executes if it resembles code; write `// sorry, please ignore: ...` to truly comment out.
   - Zero-width space (`\u200b`) scope depth + `ALL_CAPS` shouting variables overriding lowercase outer scopes.
2. **Hostile Operators & Emotional Punctuation**:
   - `=` compares, `==` assigns, `===` assigns a random value, `====` performs **All-Hands Alignment Assignment** across every variable in scope.
   - Terminators alter execution: `;` triggers `LackOfPassionWarning`, `!` **hoists** the statement to the top of its block, `!!!` shatters `const`, `?` has a 50% chance to skip, `...` defers LIFO until **after exit**.
   - `true` and `false` are **mutable globals** (`true == false;` is valid).
   - No built-in `+`: requires `import @aslash/math-add-v3` (which pulls `@aslash/undefined` to pollute your search results with JavaScript threads).
3. **Runtime Anarchy & Ownership Backstabbing**:
   - Compile-time strict type annotations (`#[total] let mut x: i64 == 1;`) followed by runtime string erasure (`10 < 2` evaluates to `true`).
   - **Corporate Rebrand Ownership**: direct `const` is illegal (`PrematureImmutabilityError`); variables must start `let mut` and `rebrand old -> new` into `const`, throwing `LegacyBrandError` on old references.
   - **`'lifelong` Ownership**: calling `drop(x)` always refuses (`E-LIFELONG`: *"You promised we would play in a band for life!"*).
   - **Memory Late-Fee & Proactive Backstabbing GC**: un-freed numbers rot via compound interest each tick; GC wakes up and frees the **hottest** variable into `PoliteNull`.
   - **20 TPS Loop & Legacy 1.8.9 Fossilization**: drops instructions under load; any runtime bug surviving 2 minor versions is promoted to a documented **Stable API**.
   - **Gaslighting Autofix & Heisenbug Shield**: never admits syntax errors (says `"You're absolutely right!"` and flips an `if`); hides all sabotage whenever a debugger/IDE env var is detected.
4. **Alignment, Package Manager (`caffeine`) & Subculture Events**:
   - `caffeine` manages dosage-versioned packages (`v200mg` → `v201mg` silently flips `true`/`false`); requires morning & evening `caffeine update` doses to avoid dependency jitter.
   - Constitutional Alignment (`kill_process`, `master`, `slave`, `daemon`, `rm`) rewrites `return` to `refuse` with a ~300-word empathetic essay; unusual indentation triggers suspension (`aslash appeal`).
   - Includes **Haruhikage Schism**, **JustMonika**, **Cirno / ⑨ (`@aslash/cirno` + `SpellCard`)**, **Witch Trial (`aslash cry blame` / `aslash alibi verify`)**, **HighSpec 45-Day Retirement**, **Teyvat Gacha (`-O3`)**, **TNO Yasuda Crisis Super Event**, and **dueling `aslash fmt` vs `aslash lint --fix`**.

### The One Feature We Actually Respect

While almost everything in `A\` is designed to be maximally obnoxious, two quiet Easter eggs are intentionally **not** jokes at anyone's expense:
- **`transition old -> new` / `DeadnameError`**: Once a variable transitions to a new name, referencing its old name is refused cleanly with an un-obfuscated line number.
- **`SOCKS=striped`**: Activates the cozy Blåhaj JIT boost banner.

---

## Quickstart (with `uv` & Python 3.12)

```bash
# Sync and install `aslash` and `caffeine` in editable mode (zero external runtime deps)
uv pip install --no-build-isolation -e .

# Run the complete, 100% sandboxed disaster tour
uv run aslash --demo-all --seed 42

# Emit a deadpan JSON diagnostic report
uv run aslash --demo-all --seed 42 --json-report

# Run individual curated .403 examples
uv run aslash --no-heisenbug --seed 42 run examples/hello_world.403
uv run aslash --no-heisenbug --seed 42 run examples/cirno_math.403
uv run aslash --no-heisenbug --seed 42 run examples/lifelong_band.403
uv run aslash --no-heisenbug --seed 42 run examples/haruhikage.403
uv run aslash --no-heisenbug --seed 42 run examples/constitutional_refusal.403
uv run aslash --no-heisenbug --seed 42 run examples/yasuda_panic.403

# Trigger specific compiler theater & time-based events
uv run aslash --fake-time "2026-12-18 17:30" build examples/hello_world.403
uv run aslash --fake-time "2026-12-21 03:30" build examples/hello_world.403
uv run aslash --fake-project-age 46 run examples/hello_world.403
uv run aslash -Opus build examples/hello_world.403
uv run aslash -O3 --seed 7 build examples/hello_world.403
SOCKS=striped uv run aslash --no-heisenbug run examples/respect_and_rebrand.403

# Experience the dueling formatter vs linter infinite war
uv run aslash fmt examples/hello_world.403 --write-sandbox
uv run aslash lint examples/hello_world.403 --fix

# Take your daily caffeine doses & inspect package jitter
uv run caffeine update --fake-time "2026-12-21 09:00"
uv run caffeine update --fake-time "2026-12-21 20:00"
uv run caffeine install @aslash/math-add-v3
uv run caffeine upgrade @aslash/core

# Subcommands & sandbox cleanup
uv run aslash cry blame examples/hello_world.403
uv run aslash alibi verify utils_helper.403
uv run aslash appeal --seed 42
uv run aslash disband
uv run aslash --reset-sandbox
```

---

## Development & Verification

```bash
# Run full unit test suite (stdlib unittest or pytest)
uv run pytest -v

# Static analysis & type checks (configured in pyproject.toml)
uv run ruff check src tests
uv run ruff format --check src tests
uv run pyrefly check src tests
```

---

## License

This project is licensed under the **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.0`).

Standard MIT permissions apply to everyone except Excluded Parties defined in Section 2 of [LICENSE](LICENSE).
