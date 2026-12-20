# A\ (A-Slash) — Revised Design & Implementation Plan

> **Tagline**: *The World's Worst Serious-Looking Programming Language — Zero-Safety, Garbage-Driven Development, Blazingly Slow.*
> **Toolchain**: `uv` + Python 3.12 (zero external runtime or build dependencies)
> **Default Language**: English (CLI, diagnostics, refusals, examples, tests, docs)
> **Safety Boundary**: 100% sandboxed inside `.aslash_sandbox/`. Never modifies, deletes, or locks real project files or real `.git`.

---

## 1. File Extension Consolidation (No Extension Soup)

- **Canonical source extension**: `.403` (HTTP 403 Forbidden; also accepts literal `.a\` for shell-escaping pain: `aslash run main.a\\`).
- **Compiled artifact extension**: `.deprecated` (emitted on build; compiling between `03:00–04:59` adds a gentle late-night check-in).
- All subculture & engineering mechanics live inside **actual syntax, imports, pragmas, compiler flags, and runtime events** rather than 18 disconnected file extensions. `--mode <name>` exists strictly for deterministic demos and CI tests.

---

## 2. Core Cursed Language Architecture (6 Layers of Mutual Sabotage)

1. **Lexical & Structural Hostility**
   - Mandatory legal waiver header: `#pragma i_accept_all_liability`.
   - Simultaneous Python indentation + `{}` + `;` (when indent depth and brace depth disagree, the parser **averages them**).
   - Whitespace control flow (`\t` = `if`, 2 spaces = `else`, 3 spaces = `while`) + `\u200b` zero-width space scope depth + `ALL_CAPS` "shouting" variables overriding lowercase outer scopes.
   - **Executable Passive-Aggressive Comments**: plain `// ...` is still parsed/evaluated (or lowers compiler mood); truly ignored comments require `// sorry, please ignore: ...`.
   - **Deduplicated Praise Tax**: every 15 lines must include a unique `// praise: ...` (≥15 chars praising the `A\` designer), or the compiler goes on strike.
   - Lazy variable names (`a`, `b`, `tmp`, `foo`, `x1`) deduct Developer Credibility Score.

2. **Hostile Operators & Emotional Punctuation**
   - `=` equality comparison, `==` assignment, `===` random assignment, `====` **All-Hands Alignment Assignment** (sets every variable in scope to the same value).
   - Emotional terminators: `;` (normal + `LackOfPassionWarning`), `!` (hoisted to run first in block), `!!!` (breaks `const` immutability at audit-score cost), `?` (50% chance to skip), `...` (deferred LIFO after `return`/exit).
   - `true` and `false` are **mutable globals** (`true == false;` is valid!).
   - No built-in `+ - * /`: arithmetic requires `import @aslash/math-add-v3` (which depends on `@aslash/undefined` for maximum SEO pollution).

3. **Static-Type Theater & Runtime Anarchy**
   - Strict compile-time bureaucracy (`#[total] #[memory_safe] #[probably_works]`, explicit `: i64` / `: bool` / `: str`), followed by **total runtime string erasure** (`10 < 2` evaluates lexicographically to `true`).
   - **Five-Valued Quantum Booleans**: `true`, `false`, `maybe` (re-rolls on every read, so `x = x` can be `false`), `later` (collapses at exit), `works_on_my_machine` (truthy under debugger/IDE, falsy otherwise).
   - **`0.5`-Based Array Indexing with Half-Splicing**: elements live at `0.5, 1.5, 2.5...`; integer indices like `arr[1]` average numbers or splice two strings in half.

4. **Ownership, Memory Rot, Backstabbing GC & PoliteNull**
   - **Corporate Rebrand Ownership**: declaring `const` directly throws `PrematureImmutabilityError`; variables start `let mut` and must `rebrand old -> new` into `const`, after which using `old` throws `LegacyBrandError`.
   - **Respectful Easter Egg (Option B — *The One Feature We Actually Respect*)**: `transition old -> new` freezes with `DeadnameError` if `old` is referenced afterward, and `SOCKS=striped` enables cozy Blåhaj JIT boost. Both are explicitly framed positively, never mocked.
   - **`'lifelong` Ownership (MyGO "Play in a band for life!" meme)**: all variables default to `'lifelong`; calling `drop(x)` always refuses (`"You promised we would play in a band for life!"`, code `E-LIFELONG`) until simulated OOM.
   - **Memory Late-Fee**: un-freed numbers rot via compound interest each step (`1 -> 1.00042...`); strings slowly decay.
   - **Proactive Backstabbing GC**: fires under load and specifically frees the **hottest (most-referenced)** variable, turning it into **`PoliteNull`** (`"Sorry to bother you"`), which silently flows into subsequent computations.

5. **Gaslighting Compiler, 20 TPS Loop & Legacy 1.8.9 Fossilization**
   - **Gaslighting "AI Autofix" Parser**: never admits syntax errors; claims `"You're absolutely right!"` and silently mutates your AST (e.g., inverting an `if` condition).
   - **Heisenbug Shield**: detects `DEBUG` / `VSCODE_*` / `PYCHARM_*` / IDE env vars and switches to "Everything is Fine" mode, disabling runtime sabotage.
   - **20 TPS Fake `async/await`**: single-threaded tick loop that drops/skips statements when overloaded.
   - **Legacy 1.8.9 Bug Ossification**: runtime errors surviving 2 versions in `.aslash_sandbox/state.json` get promoted to **`Stable API`**; fixing them afterward throws `BreakingChangeError`.
   - Reverse-moving fake progress bar, Friday ≥17:00 Work-Life Balance refusal, single-error ±30-line offset blaming (`CODA`, `FERMATA`, `OBLIVION`, `SCHISM`, `LIFELONG`).

6. **Alignment, Subculture Events & Dueling Toolchain**
   - **`caffeine` Package Manager**: versions in `v200mg`/`v400mg`; requires morning & evening `caffeine update` doses or dependency resolution jitters; minor bump `v200mg -> v201mg` silently flips `true`/`false`.
   - **A\ Alignment & Suspension**: `-Haiku`/`-Sonnet`/`-Opus` (`-Opus` burns 12,000 thinking tokens, reports 40GB RAM, says `"You're absolutely right!"`, breaks sandboxed output, hits 5-hour quota); Constitutional filter (`kill_process`, `master`, `slave`, `daemon`, `rm`) replaces `return` with `refuse` and prints a ~300-word ultra-polite refusal essay; unusual indentation triggers suspension locking sandbox `.git` (`aslash appeal` to contest).
   - **Haruhikage Schism (MyGO / Ave Mujica)**: mentioning `Haruhikage` / `春日影` splits sandbox repo into hostile `CRYCHIC/` and `AveMujica/` directories (`"Why did you compile Haruhikage?! All you ever think about is yourself (and your own memory)!"`); `aslash disband` dissolves sandbox deps with `"Wishing you all the best in your future endeavors."`.
   - **JustMonika (DDLC)**: `import @aslash/monika` quarantines other sandbox `.403` files into `.aslash_sandbox/quarantine/` and writes `// sorry, please ignore: I fixed the repo for you :)`.
   - **Cirno / ⑨ (Touhou)**: `import @aslash/cirno` makes `1 + 1 = 9`, `> 9` throws `BakaOverflow`, `SpellCard` catches errors or prints `"Pichuun! Completely battered and bruised."`.
   - **Witch Trial (Majo)**: multi-file failure / `aslash cry blame` / `aslash alibi verify` accuses an innocent sandbox file, demands `Alibi`, votes to quarantine (supports `--non-interactive`), and flips to Dark/Blackened diagnostics if an innocent is executed.
   - **HighSpec (ATRI)**: boasts `"I am high-spec, after all!"` despite terrible speed; refuses to run after 45 days of project age.
   - **Teyvat Gacha (`-O3`)**: 160 compute credits/pull, 0.6% rate, 90-pull hard pity; dead-end syntax prints `"How about we compile the area ahead of us later?"`.
   - **TNO Yasuda Crisis & Super Event**: high corporate collapse / `panic!` triggers sandbox dep wipe + full-screen ANSI Super Event box.
   - **`aslash fmt` vs `aslash lint --fix`**: genuinely opposite rules on real `.403` files causing an endless oscillation loop.

---

## 3. Live Implementation Progress

- [x] **Step 1**: Initialize `uv` Python 3.12 environment, zero-dep PEP 517 build backend, `pyproject.toml`, `.python-version`, `.gitignore`, and `PLAN.md`
- [x] **Step 2**: Build `.aslash_sandbox/` manager (`sandbox.py`) and `caffeine` package manager (`caffeine.py`)
- [x] **Step 3**: Implement cursed lexer & gaslighting parser (`lexer_parser.py`)
- [x] **Step 4**: Implement cursed runtime engine (`runtime.py`) + Ruff/Pyrefly project config
- [x] **Step 5**: Implement alignment/风控 (`alignment.py`), subculture events (`events.py`), and dueling `fmt`/`lint` (`fmt_lint.py`)
- [x] **Step 6**: Build `aslash` CLI (`cli.py`) with all flags, subcommands, JSON report, and `--demo-all`
- [x] **Step 7**: Create English `.403` examples (`examples/`), comprehensive `unittest` suite (`tests/`), and academic-parody `README.md`
- [x] **Step 8**: Install editable package via `uv`, run full test suite and `aslash --demo-all`, initialize git, verify zero real-file contamination
