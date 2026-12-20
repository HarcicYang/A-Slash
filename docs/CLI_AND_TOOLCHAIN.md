# `A\` (A-Slash) CLI, Toolchain, IR & Self-Hosting Reference

**English** | [简体中文](CLI_AND_TOOLCHAIN.zh-CN.md) | [Language Specification](LANGUAGE_SPEC.md)

---

## 1. `aslash` CLI Reference

### 1.1 Global Flags
| Flag | Description |
| :--- | :--- |
| `--seed <int>` | Fix the PRNG seed for deterministic demos, tests, and recordings. |
| `--fake-time "YYYY-MM-DD HH:MM"` | Simulate current wall-clock time (Friday ≥17:00 WLB, 03:00–04:59 check-in, `caffeine` dose slots). |
| `--fake-project-age <days>` | Simulate project age in days (`> 45` triggers HighSpec retirement). |
| `--mode <mode>` | Force a specific mode (`constitutional`, `monika`, `cirno`, `witch`, `highspec`, `teyvat`, `tno`, `legacy189`, `lifelong`, `mygo`, `suspend`, `homo`). |
| `--opt <tier>` / `-Haiku` / `-Sonnet` / `-Opus` / `-O3` | Select a real AST optimization pass or Teyvat `-O3` gacha banner. |
| `--demo-all` | Execute the 10-part end-to-end sandboxed showcase. |
| `--json-report` | Output structured JSON diagnostics instead of terminal text. |
| `--reset-sandbox` | Delete and cleanly re-initialize `.aslash_sandbox/`. |
| `--non-interactive` | Automatically vote in interactive events (CI/script friendly). |
| `--slow` | Enable real `time.sleep` delays during progress bar & runtime ticks. |
| `--no-heisenbug` | Ignore IDE/debugger environment variables (`DEBUG`, `VSCODE_*`, `PYCHARM_HOSTED`, etc.). |
| `--chaos-index` | Use `now.second % 13` as array base index instead of `0.5`. |
| `--sandbox-dir <path>` | Override the workspace root containing `.aslash_sandbox/`. |

### 1.2 Subcommands
| Command | Behavior |
| :--- | :--- |
| `aslash run <file.403 \| file.a\ \| file.banned>` | Compile (if source) and execute; or verify SHA-256 and directly run a compiled `.banned` IR artifact. |
| `aslash build <file.403>` | Run the real compiler pipeline (`StageProgressBar`) and emit `.aslash_sandbox/artifacts/<stem>.banned`. |
| `aslash repl` | Launch the interactive REPL with multi-line `{}` blocks and `:vars`, `:fns`, `:ticks`, `:help`, `:quit`. |
| `aslash bootstrap [--compiler ...] [--verify ...]` | Execute the real 3-stage self-hosting proof (`Stage 0 -> Stage 1 -> Stage 2 -> Stage 3` SHA-256 fixed point). |
| `aslash fmt <file.403> [--check \| --write-sandbox]` | Format with Formatter dogma (4 spaces, `'`, `;`, `snake_case`, top praise). |
| `aslash lint <file.403> [--fix]` | Lint/autofix with exact opposite Linter dogma (3 spaces, `"`, `!`, `camelCase`, bottom praise). |
| `aslash appeal` | Appeal a simulated compiler suspension (probabilistic restoration & fake `.git` unlock). |
| `aslash disband` | Dissolve sandboxed package records (`E-OBLIVION`: *"Wishing you all the best in your future endeavors."*). |
| `aslash alibi verify <module>` | Check whether a module has a valid Witch Trial alibi (or was already quarantined). |
| `aslash cry build/run/blame [file]` | Blame-shifting wrappers (`cry blame` reads real `git log` read-only and launches Witch Trial). |

---

## 2. Compiler Pipeline, Real Optimization Passes & `.banned` IR

### 2.1 Real Stage-Driven Progress Bar (`StageProgressBar`)
During `aslash build` / `aslash run` on a TTY, `StageProgressBar` animates in-place (`\r`) across **real compiler stages** with real `time.perf_counter()` millisecond timings:
1. `reading <file>` (`14%`)
2. `resolving caffeine` (`48%`)
3. `parsed N stmts` (`82%`) → regresses to `31%` if real warnings/gaslights are emitted; **aborts at `48%`** on compile errors!
4. `opt -<tier>` (`91%`)
5. `serializing IR` (`102%`)
6. `hashing SHA-256` (`-4%`)
7. `wrote <stem>.banned` (`100%`)

### 2.2 Real AST Optimization Passes
- **`-Haiku`**: Real AST pruning pass—keeps `import` and `fn_def` declarations and truncates top-level executable statements to **3 statements**.
- **`-Sonnet`**: Real compile-time constant folding pass over integer literal binary expressions (`+`, `-`, `*`).
- **`-Opus`**: Real AST sabotage pass—swaps `if`/`else` branches and inverts literal `true`/`false`, writes the sabotaged `.banned` IR artifact to `.aslash_sandbox/artifacts/`, and persists a **real 5-hour cooldown** (`opus_cooldown_until`) in `.aslash_sandbox/state.json`.
- **`-O3`**: Requires unlocking via the Teyvat Gacha Banner (`160` compute credits/pull, `0.6%` 5-star rate, **90-pull hard pity**). Once unlocked, future `-O3` runs spend 0 credits and activate real **constant folding**, **Dead Code Elimination**, **no 20 TPS overload drops**, and **VM pure-function memoization** (accelerating recursive `fib` by ~200–500×!).

### 2.3 `.banned` IR Format (`aslash-ir-v1`)
A compiled `.banned` file is a JSON IR payload containing:
- `format`: `"aslash-ir-v1"`
- `compiler_version`, `source_name`, `source_dir`, `compiled_at`, `opt_level`, `guarantee: "Zero-Safety"`
- `sha256`: SHA-256 hex digest of `json.dumps(instructions, sort_keys=True, separators=(",", ":"))`
- `instructions`: Serialized list of `Stmt` AST-IR nodes (`kind`, `line`, `terminator`, `scope_depth`, `annotations`, `data`)

On `aslash run foo.banned`, `load_banned_artifact()` recomputes the SHA-256 checksum over `instructions` and rejects tampered or corrupted artifacts before execution.

---

## 3. `caffeine` Package Manager

| Command | Behavior |
| :--- | :--- |
| `caffeine update [--fake-time ...]` | Log a `morning` (`05:00–13:59`) or `evening` (`14:00–04:59`) dose in `.aslash_sandbox/state.json`. Missing either dose triggers dependency withdrawal jitter. |
| `caffeine install <pkg>` | Install a package (and micro-deps such as `@aslash/undefined`) as real JSON manifests + `.403` module files inside `.aslash_sandbox/packages/`. |
| `caffeine upgrade [pkg]` | Increment version by `+1mg` (e.g. `v200mg` → `v201mg`) and bump `minor_version`. **Odd mg versions silently swap `true` and `false` semantics at runtime!** |
| `caffeine list` / `caffeine status` | Inspect installed packages, daily dose compliance, jitter risk, and boolean polarity. |

Built-in registry packages:
- `@aslash/core` (`v200mg`)
- `@aslash/math-add-v3` (`v300mg`, depends on `@aslash/is-number-probably` and `@aslash/undefined`)
- `@aslash/undefined` (`v0mg`, SEO pollution alias `Undefined`)
- `@aslash/cirno` (`v9mg`, `1 + 1 = 9`, `> 9` throws `BakaOverflow`)
- `@aslash/monika` (`v1mg`, single-file sandbox workspace enforcement)
- `@aslash/homo` (`v114mg`, `114514` decomposition & black-tea heap audit)

---

## 4. Safety Sandbox Architecture (`.aslash_sandbox/`)

Every stateful or chaotic action is strictly confined inside `.aslash_sandbox/` and guarded by `Sandbox.assert_inside_sandbox()`:

```text
.aslash_sandbox/
  state.json           # Persistent doses, cooldowns, gacha pity, Legacy 1.8.9 bugs, dark mode, suspension
  artifacts/           # Compiled `.banned` IR artifacts
  packages/            # Installed `caffeine` `.json` manifests + `.403` micro-modules
  quarantine/          # JustMonika & Witch Trial quarantined copies (real files untouched)
  repos/               # Haruhikage Schism hostile forks (`CRYCHIC/`, `AveMujica/`)
  fake_git/            # Simulated `HEAD.lock` for Risk Engine suspension (real `.git` untouched)
  workspace/           # Staged sandbox copies (`fmt --write-sandbox`, `lint --fix`, `monika.403`)
  docs/                # Auto-generated `LEGACY_189_STABLE_API.md` bug promotions
```

Run `aslash --reset-sandbox` at any time to wipe and re-initialize `.aslash_sandbox/`.

---

## 5. 3-Stage Self-Hosting Bootstrap (`selfhost/aslashc.403`)

`selfhost/aslashc.403` is a complete `A\` compiler written purely in `.403` (with 34 unique Praise Tax comments, `0.5`-based array indexing, and `#[pinned]` tables). Running `uv run aslash bootstrap` executes:

1. **Stage 0 (Python host)** compiles `selfhost/aslashc.403` → `aslashc.banned` (**Stage 1**)
2. **Stage 1 (`aslashc.banned` on A\ VM)** compiles `selfhost/aslashc.403` → `aslashc_stage2.banned` (**Stage 2**)
3. **Stage 2 (`aslashc_stage2.banned` on A\ VM)** compiles `selfhost/aslashc.403` → `aslashc_stage3.banned` (**Stage 3**)
4. **Fixed-Point Verification**: Asserts `sha256(Stage 2 instructions) == sha256(Stage 3 instructions)`.
5. **End-to-End Verification**: Uses Stage 2 to compile `examples/fibonacci.403` into `.banned` IR and executes it to verify `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]` and `55`.
