# `A\` (A-Slash) Language Specification & Survival Manual

**English** | [简体中文](LANGUAGE_SPEC.zh-CN.md) | [CLI & Toolchain Reference](CLI_AND_TOOLCHAIN.md)

This document is the complete, technically accurate reference for writing real, working (and genuinely cursed) programs in **`A\` (A-Slash)** `v0.4.03`.

---

## 1. Source Files, Headers & Comments

### 1.1 File Extensions
| Extension | Role |
| :--- | :--- |
| `.403` | Canonical source file extension (`HTTP 403 Forbidden`). |
| `.a\` | Supported shell-escaping alias (invoke as `aslash run main.a\\`). |
| `.banned` | Compiled executable IR artifact (`aslash-ir-v1`), runnable directly via `aslash run foo.banned`. |

### 1.2 Mandatory Legal Waiver
The **first non-empty line** of every `.403` source file MUST be:

```text
#pragma i_accept_all_liability
```

Omitting it causes compilation to abort immediately with `E-CODA`.

### 1.3 Praise Tax (Deduplicated)
For any file with **15 or more lines**, the compiler requires at least `floor(total_lines / 15)` **unique** praise comments:

```text
// praise: The A\ designer crafted a visionary monument of memory chaos.
```

Rules enforced at compile time:
1. Must start with `// praise:`.
2. Body must be **≥ 15 characters** and mention `A\`, `aslash`, `designer`, `author`, `creator`, `architect`, `genius`, `visionary`, `brilliant`, `masterpiece`, or `language`.
3. **Deduplication**: Copy-pasting the same compliment triggers an immediate compile error (`E-CODA`).

### 1.4 Executable Passive-Aggressive Comments
Plain `// ...` comments are **NOT ignored** by the parser:
- If the text after `//` looks like code (contains `==`, `print(`, `drop(`, `panic(`, `rebrand `, or `transition `), it is **parsed and executed as live production code** (`[COMMENT-EXEC]`).
- Otherwise, it lowers `compiler_mood` (`-10`) with a warning.

To write a comment that is **actually ignored**, you must apologize first:

```text
// sorry, please ignore: print("this will genuinely not execute")!
```

---

## 2. Blocks, Whitespace & Scoping

### 2.1 Simultaneous Indentation + `{}` + Block Averaging
`A\` uses `{ ... }` blocks AND checks 4-space indentation depth:
- When a line's indentation depth disagrees with its `{}` brace depth, the parser **averages the two depths** (`(indent_depth + brace_depth) // 2`) and **physically relocates the statement** into the averaged block depth (`[BLOCK-AVG]`).
- *Example*: An un-indented line (`indent=0`) inside a depth-1 `if false = true { ... }` block (`brace=1`) averages to depth `0` and **escapes the `if` block**, executing unconditionally!

### 2.2 Whitespace Control Flow Shorthand
In addition to standard `if`, `else`, and `while` keywords, leading whitespace can introduce control blocks:
- Leading `\t` (Tab) ending with `{` → `if`
- Exactly 2 leading spaces with `{` → `else`
- Exactly 3 leading spaces ending with `{` → `while`

*(Caution: mixing tabs and spaces increments `unusual_indentation_score`; reaching `≥ 6` triggers Risk Engine suspension.)*

### 2.3 Zero-Width Space (`\u200b`) Scope & Shouting `ALL_CAPS`
- Each `\u200b` character on a line encodes `scope_depth`. Cross-depth accesses emit `[ZWSP-SCOPE]` warnings (and still leak under Zero-Safety).
- An **`ALL_CAPS`** identifier (e.g. `COUNT`) shouts louder than a lowercase identifier of the same name (`count`) and **overrides it across scope boundaries** (`[SHOUT-SCOPE]`).
- Lazy variable names (`a`, `b`, `c`, `x`, `y`, `z`, `tmp`, `temp`, `foo`, `bar`, `baz`, `x1`, `y1`, `val`) deduct `15` points from `developer_credibility`.

---

## 3. Operators & Emotional Statement Terminators

### 3.1 Assignment & Equality
| Operator | Meaning |
| :---: | :--- |
| `=` | Equality comparison (after runtime string erasure!). |
| `!=`, `<`, `>`, `<=`, `>=` | Comparisons (lexicographic strings by default; use `cmp_*` for numbers!). |
| `==` | Standard variable / array-element assignment. |
| `===` | Random chaotic assignment (`42`, `"probably_fine"`, `0.5`, `PoliteNull`, `9`, `true`). |
| `====` | **All-Hands Alignment Assignment**: sets **every** mutable variable in the current frame to the RHS value. |

### 3.2 Arithmetic & Logic
| Operator | Notes |
| :---: | :--- |
| `+` | **Not built-in!** Requires `import @aslash/math-add-v3;` (or `@aslash/cirno`). Concatenates if either side is `str`. |
| `-`, `*`, `/`, `//`, `%`, `**` | Numeric arithmetic and right-associative exponentiation (`**`); division by zero records a `DivideByZero` error toward Legacy 1.8.9 Stable API promotion. |
| `&`, `\|`, `^`, `~`, `<<`, `>>` | Integer bitwise AND, OR, XOR, NOT, left shift, and right shift. |
| `and` / `&&`, `or` / `\|\|`, `not ` | Short-circuit logical operators. |

### 3.3 Emotional Terminators (Control Execution Order!)
Every non-block statement ends with a terminator that **actively modifies execution semantics**:

| Terminator | Behavior |
| :---: | :--- |
| `;` | Normal sequential execution; emits `LackOfPassionWarning`. |
| `!` | **Urgent Hoisting**: hoisted to execute at the **start of its block** (right after `import`/`fn_def`, BEFORE earlier `;` statements and control blocks!). |
| `!!!` | **Desperate Override**: shatters `const` immutability on frozen variables at the cost of `+25` `audit_score`. |
| `?` | **Hesitant Suggestion**: 50% chance to be skipped at runtime (suppressed in Heisenbug mode). |
| `...` | **Passive-Aggressive Defer**: pushed onto a LIFO stack and executed **after `return` / program exit**. |

---

## 4. Types, Quantum Booleans & `0.5`-Based Arrays

### 4.1 Static-Type Theater & Runtime String Erasure
- Compile time enforces strict annotations (`let mut count: i64 == "abc";` throws `StaticTypeTheaterError`).
- Contract annotations (`#[total]`, `#[memory_safe]`, `#[probably_works]`, `#[pinned]`) are parsed before declarations; omitting them triggers `[CONTRACT]` disapproval.
- **At runtime, raw comparisons (`=`, `!=`, `<`, `>`) coerce both operands to `str`**:
  - `10 < 2` evaluates as `"10" < "2"` → **`true`**.
  - For reliable numeric comparisons in real programs, use `cmp_lt`, `cmp_le`, `cmp_gt`, `cmp_ge`, `cmp_eq`.

### 4.2 Five-Valued Quantum Booleans & Mutable Globals
- `true` and `false` are **mutable global variables**, not reserved keywords (`true == false;` is valid!).
- `maybe` re-rolls randomly **on every single evaluation** (`maybe = maybe` can be `false`).
- `later` remains undecided until program shutdown (`[QUANTUM-EXIT]`).
- `works_on_my_machine` evaluates to `true` iff a debugger/IDE environment variable is detected (Heisenbug mode), and `false` otherwise.

### 4.3 `0.5`-Based Array Indexing & Half-Splicing
By default, arrays are indexed starting at **`0.5`** (`--chaos-index` uses `now.second % 13`):
- `arr[0.5]` → element 0
- `arr[1.5]` → element 1
- `arr[i + 0.5]` → element `i`
- **Integer indices (e.g. `arr[1]`) half-splice neighbors**:
  - For strings (`["alpha", "beta"]`): `arr[1]` returns `"al" + "ta"` = `"alta"`.
  - For numbers (`[10, 20]`): `arr[1]` returns `15.0` (average).
- Out-of-bounds reads return `PoliteNull` (`"Sorry to bother you"`) and count toward Legacy 1.8.9 Stable API promotion.

---

## 5. Ownership, Memory Economics & Control Flow

### 5.1 Variables, Rebranding & Respectful Transitions
- Direct `const` declarations are forbidden (`PrematureImmutabilityError`). Every variable starts as `let mut`.
- **`rebrand old -> new;`**: Freezes the value as `const` under `new`; referencing `old` throws **`LegacyBrandError`** (`E-OBLIVION`).
- **`transition old -> new;`** *(Respectful Easter Egg)*: Freezes under `new`; referencing `old` throws **`DeadnameError`** (`E-CODA`) with the **exact un-obfuscated line number**.
- **`#[pinned]`**: Protects a mutable variable from Memory Late-Fee rot and Proactive Backstabbing GC.

### 5.2 `'lifelong` Ownership, Memory Late-Fee & Proactive GC
- **`drop(x);`**: Refused under `'lifelong` ownership (`E-LIFELONG`: *"You promised we would play in a band for life!"*).
- **Memory Late-Fee**: Every global execution tick, un-frozen, un-pinned global numbers rot via `val = round(val * 1.00042 + 0.00042, 6)`; aged strings accumulate trailing `!`.
- **Proactive Backstabbing GC**: Every 5 global ticks, identifies the **most-referenced (`max reads`) un-pinned global variable** and frees it into **`PoliteNull`** (`"Sorry to bother you"`), which silently concatenates into subsequent operations.

### 5.3 Functions, Loops, Modules & Exceptions
```text
#pragma i_accept_all_liability
// praise: The A\ designer made functions, loops, and imports actually work.
import @aslash/math-add-v3;
import "./math_helpers.403";

fn factorial(n: i64) -> i64 {
    if cmp_le(n, 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

#[total] #[pinned] let mut acc: arr == []!
for k in range(1, 6) {
    push(acc, factorial(k));
}
print(acc);

SpellCard {
    drop(acc);
} catch {
    print("Caught E-LIFELONG inside SpellCard barrier!");
}
```

- `fn name(p1: T1, p2: T2) -> RetT { ... }` supports recursion (depth guard: `128`). Local parameters are automatically `#[pinned]`.
- `while cond { ... }` (guard: `10000` iterations -> `E-FERMATA`), `for item in iterable { ... }`, `break;`, `continue;`.
- `import "./relative.403";` parses and executes local `.403` modules relative to the importing file (deduplicated against circular imports).
- `SpellCard { ... } catch { ... }` catches runtime `ASlashRuntimeError` exceptions.
- `panic("msg")!` aborts execution and triggers a TNO ANSI Super Event.

---

## 6. Built-In Standard Library Reference

| Category | Functions |
| :--- | :--- |
| **Core & Terminal** | `print(x)`, `len(x)`, `str(x)`, `int(x)`, `float(x)`, `typeof(x)`, `input(prompt)`, `read_key(prompt)`, `clear_screen()`, `colorize(text, ansi_code)` |
| **Math & RNG** | `abs(x)`, `floor(x)`, `ceil(x)`, `min(a, b, ...)`, `max(a, b, ...)`, `rand_int(lo, hi)`, `homo(n)` *(114514 exact decomposition)* |
| **Numeric Comparisons** | `cmp_lt(a, b)`, `cmp_le(a, b)`, `cmp_gt(a, b)`, `cmp_ge(a, b)`, `cmp_eq(a, b)` |
| **Arrays** | `range(stop)` / `range(start, stop[, step])`, `push(arr, val)`, `pop(arr)` |
| **Strings** | `split(s, sep)`, `join(arr, sep)`, `trim(s)`, `lstrip(s[, chars])`, `rstrip(s[, chars])`, `startswith(s, pre)`, `endswith(s, suf)`, `contains(hay, needle)`, `index_of(s, sub)`, `substr(s, start[, end])`, `replace(s, old, new)`, `lower(s)`, `upper(s)` |
| **Maps (Dicts)** | `map_new()`, `map_get(m, k[, default])`, `map_set(m, k, v)`, `map_has(m, k)`, `map_keys(m)` |
| **JSON, Crypto & Sandbox I/O** | `json_dumps(x)`, `json_dumps_canonical(x)`, `json_loads(text)`, `sha256(text)`, `env_get(key[, default])`, `path_name(p)`, `path_parent(p)`, `read_file(path)`, `write_sandbox_artifact(stem, content)` |
| **Networking (HTTP / TCP / DNS)** | `http_get(url[, headers[, timeout]])`, `http_post(url[, body[, headers[, timeout]]])`, `http_request(method, url[, body[, headers[, timeout]]])`, `http_serve_once(host, port, status, body[, ctype[, timeout]])`, `url_parse(url)`, `url_encode(data)`, `url_decode(text)`, `dns_lookup(host)`, `tcp_probe(host, port[, timeout])`, `tcp_send(host, port, payload[, timeout[, max_bytes]])` |

---

## 7. Practical Survival Guide (Writing Real Programs in `A\`)

1. Start line 1 with `#pragma i_accept_all_liability`.
2. Add one unique `// praise: ...` (≥15 chars mentioning `A\`/designer) per 15 lines.
3. Add `import @aslash/math-add-v3;` if you use `+`.
4. Annotate important global variables with `#[total] #[pinned]` (or freeze them via `rebrand`/`transition`) to prevent rot and Proactive GC.
5. Use `;`—**not `!`**—for sequential statements and `return` statements inside functions (since `!` hoists to the top of its block!).
6. Use `cmp_lt`/`cmp_le`/`cmp_gt`/`cmp_ge`/`cmp_eq` instead of raw `<`/`>`/`=` for numeric comparisons.
7. Index arrays at `i + 0.5` (e.g., `arr[0.5]`, `arr[1.5]`).
8. Comment out code with `// sorry, please ignore: ...`, never bare `// ...`.
9. Run `caffeine update` morning and evening (or pass `--fake-time`) to prevent `v201mg` boolean inversion jitter.
