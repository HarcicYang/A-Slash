# `A\` (A-Slash) 语言规范与生存手册

[English](LANGUAGE_SPEC.md) | **简体中文** | [CLI 与工具链参考](CLI_AND_TOOLCHAIN.zh-CN.md)

本文档是 **`A\` (A-Slash)** `v0.4.03` 的完整技术规范与实用编写指南，所有条目均与当前解释器/编译器实现一一对应。

---

## 1. 源文件、文件头与注释规则

### 1.1 文件扩展名
| 扩展名 | 用途 |
| :--- | :--- |
| `.403` | 官方唯一标准源码扩展名（HTTP `403 Forbidden`）。 |
| `.a\` | 支持的 Shell 转义彩蛋扩展名（执行方式：`aslash run main.a\\`）。 |
| `.banned` | 编译生成的带校验可执行 IR 字节码产物（`aslash-ir-v1`），可直接 `aslash run foo.banned`。 |

### 1.2 强制法务免责声明
每个 `.403` 文件的**第一个非空行**必须严格为：

```text
#pragma i_accept_all_liability
```

缺失会立即以 `E-CODA` 终止编译。

### 1.3 防抄袭“夸夸税”（Praise Tax）
对于行数 **≥ 15 行**的源码，编译期要求至少包含 `floor(总行数 / 15)` 条**互不重复**的夸夸注释：

```text
// praise: The A\ designer crafted a visionary monument of memory chaos.
```

编译期强校验规则：
1. 必须以 `// praise:` 开头。
2. 正文长度 **≥ 15 字符**，且包含 `A\`、`aslash`、`designer`、`author`、`creator`、`architect`、`genius`、`visionary`、`brilliant`、`masterpiece` 或 `language` 之一。
3. **自动查重**：复制粘贴同一句夸奖会直接报编译错误（`E-CODA`）。

### 1.4 会执行的被动攻击注释
普通 `// ...` 注释**不会被忽略**：
- 若 `//` 后内容像代码（包含 `==`、`print(`、`drop(`、`panic(`、`rebrand `、`transition `），解析器会直接将其**作为正式代码执行**（并记录 `[COMMENT-EXEC]`）。
- 否则会降低编译器情绪值 `compiler_mood`（`-10`）并发出警告。

若希望注释**真正不被执行**，必须先卑微道歉：

```text
// sorry, please ignore: print("这行现在才会真正被忽略")!
```

---

## 2. 代码块、空白规则与作用域

### 2.1 Python 缩进 + `{}` + 块深度取平均
`A\` 同时使用 `{ ... }` 代码块与 4 空格缩进检查：
- 当某行的缩进深度与 `{}` 嵌套深度不一致时，解析器**取两者的平均值** `(indent_depth + brace_depth) // 2`，并**真正把该语句重定位到平均深度对应的代码块**（`[BLOCK-AVG]`）。
- *示例*：在深度 1 的 `if false = true { ... }` 中写一行未缩进（`indent=0`）的语句，平均深度为 `0`，该语句会**逃出 `if` 块并直接执行**。

### 2.2 空白控制流简写
除常规 `if` / `else` / `while` 关键字外，行首空白也可直接构造控制块：
- 行首 `\t`（Tab）+ 行尾 `{` → `if`
- 行首恰好 2 个空格 + `{` → `else`
- 行首恰好 3 个空格 + 行尾 `{` → `while`

*（注意：混用 Tab 与空格会累加 `unusual_indentation_score`，达到 `≥ 6` 将触发风控封号。）*

### 2.3 零宽空格（`\u200b`）作用域与 `ALL_CAPS` 嗓门覆盖
- 每行的 `\u200b` 数量决定该语句的 `scope_depth`；跨深度访问会打印 `[ZWSP-SCOPE]` 警告（并在零安全模式下继续泄漏）。
- **`ALL_CAPS` 全大写变量**因“嗓门更大”，可跨作用域强行覆盖同名小写变量（`[SHOUT-SCOPE]`）。
- 使用懒人变量名（`a`/`b`/`c`/`x`/`y`/`z`/`tmp`/`temp`/`foo`/`bar`/`baz`/`x1`/`y1`/`val`）每次扣减 `15` 点开发者信用分。

---

## 3. 运算符与情绪标点终止符

### 3.1 赋值与比较
| 运算符 | 含义 |
| :---: | :--- |
| `=` | 判等比较（运行期默认先强转字符串）。 |
| `!=`, `<`, `>`, `<=`, `>=` | 比较运算（默认按字符串字典序；数值比较请用 `cmp_*`）。 |
| `==` | 普通变量 / 数组元素赋值。 |
| `===` | 随机赋值（从 `42`、`"probably_fine"`、`0.5`、`PoliteNull`、`9`、`true` 中随机抽取）。 |
| `====` | **全员对齐赋值**：把当前作用域帧内**所有**可变变量同时同步为右侧值。 |

### 3.2 算术与逻辑
| 运算符 | 说明 |
| :---: | :--- |
| `+` | **语言不内置！** 必须 `import @aslash/math-add-v3;`（或 `@aslash/cirno`）。任一侧为字符串时执行拼接。 |
| `-`, `*`, `/`, `//`, `%`, `**` | 数值运算与右结合幂运算（`**`）；除以 0 会向 Legacy 1.8.9 登记 `DivideByZero`，存活 2 个小版本后晋升为 Stable API。 |
| `&`, `\|`, `^`, `~`, `<<`, `>>` | 整数按位与、或、异或、按位取反、左移与右移运算。 |
| `and` / `&&`, `or` / `\|\|`, `not ` | 短路逻辑运算。 |

### 3.3 情绪标点终止符（真实改写执行顺序！）
每条普通语句结尾的标点都会改变执行语义：

| 标点 | 行为 |
| :---: | :--- |
| `;` | 正常顺序执行；附带 `LackOfPassionWarning`（嫌你缺乏激情）。 |
| `!` | **紧急插队**：提升到当前代码块**最前面**执行（紧跟 `import`/`fn_def` 之后，早于前面所有 `;` 语句与控制流块！）。 |
| `!!!` | **绝望强改**：强行击穿 `const` 冻结变量并修改其值（代价：`audit_score + 25`）。 |
| `?` | **社恐试探**：运行期 50% 概率跳过不执行（海森堡调试模式下关闭）。 |
| `...` | **秋后算账**：压入延迟栈，在 `return` / 程序退出之后按 LIFO 倒序执行。 |

---

## 4. 类型系统、五值量子布尔与 `0.5` 基数组

### 4.1 静态类型剧场与运行期字符串擦除
- 编译期严格校验字面量类型标注（`let mut count: i64 == "abc";` 会直接抛 `StaticTypeTheaterError`）。
- 声明前可附加契约注解（`#[total]`、`#[memory_safe]`、`#[probably_works]`、`#[pinned]`），不写会弹 `[CONTRACT]` 警告。
- **进入运行期后，原生比较符（`=`、`!=`、`<`、`>`）会将两边强制转为 `str` 比较**：
  - `10 < 2` 实际比较 `"10" < "2"` → **`true`**。
  - 写正经算法时请使用显式数值比较函数：`cmp_lt`、`cmp_le`、`cmp_gt`、`cmp_ge`、`cmp_eq`。

### 4.2 五值量子布尔与可变全局布尔
- `true` 和 `false` 是**可重新赋值的全局变量**（`true == false;` 完全合法）。
- `maybe` **每次求值都重新掷骰子**，因此 `maybe = maybe` 可能得到 `false`。
- `later` 推迟到程序退出前才塌缩（`[QUANTUM-EXIT]`）。
- `works_on_my_machine` 检测到调试器/IDE 环境变量时为 `true`，否则为 `false`。

### 4.3 `0.5` 基数组下标与劈半插值
数组默认起始下标为 **`0.5`**（传入 `--chaos-index` 时改为 `当前秒数 % 13`）：
- `arr[0.5]` → 第 0 个元素；`arr[1.5]` → 第 1 个元素；第 `i` 个元素为 `arr[i + 0.5]`。
- **传入整数下标（如 `arr[1]`）会触发相邻元素劈半插值**：
  - 字符串数组 `["alpha", "beta"]`：`arr[1]` 返回 `"al" + "ta"` = `"alta"`。
  - 数字数组 `[10, 20]`：`arr[1]` 返回均值 `15.0`。
- 越界读取返回 `PoliteNull`（`"Sorry to bother you"`），并计入 Legacy 1.8.9 历史 Bug 晋升计数。

---

## 5. 所有权、内存滞纳金、主动 GC 与控制流

### 5.1 变量生命周期与改名冻结
- 禁止直接声明 `const`（抛 `PrematureImmutabilityError`），变量出生必须为 `let mut`。
- **`rebrand old -> new;`**（大厂品牌重塑）：将值冻结为新名 `const`，再引用 `old` 抛 **`LegacyBrandError`**（`E-OBLIVION`）。
- **`transition old -> new;`**（本语言唯一真正尊重人的彩蛋）：将值冻结为 `new`，再引用 `old` 抛 **`DeadnameError`**（`E-CODA`），并给出**精确不偏移的真实行号**。
- **`#[pinned]`**：保护可变全局变量免受内存滞纳金腐烂和主动式 GC 背刺。

### 5.2 `'lifelong`、内存滞纳金与主动式 GC
- **`drop(x);`**：在默认 `'lifelong` 生命周期下永远拒绝释放（`E-LIFELONG`：*"You promised we would play in a band for life!"*）。
- **内存滞纳金**：全局每过 1 个 tick，未冻结且未 `#[pinned]` 的数字按复利腐烂 `val = round(val * 1.00042 + 0.00042, 6)`；存活较久的字符串末尾会长出 `!`。
- **主动式背刺 GC**：每 5 个全局 tick 挑出**读取次数最多**的未固定全局变量，直接释放成 **`PoliteNull`**（`"Sorry to bother you"`），静默混入后续拼接或运算。

### 5.3 函数、循环、多文件模块与异常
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

- `fn name(p1: T1, p2: T2) -> RetT { ... }` 支持真正递归（最大栈深 `128`），局部参数默认受 `#[pinned]` 保护。
- `while cond { ... }`（最大迭代 `10000` 次，超时抛 `E-FERMATA`）、`for item in iterable { ... }`、`break;`、`continue;`。
- `import "./relative.403";` 真实解析并执行相对路径本地模块（自动防止循环导入）。
- `SpellCard { ... } catch { ... }` 捕获运行期 `ASlashRuntimeError`。
- `panic("msg")!` 触发致命崩溃并弹出全屏 TNO ANSI Super Event。

---

## 6. 内置标准库速查表

| 分类 | 函数列表 |
| :--- | :--- |
| **核心与终端交互** | `print(x)`、`len(x)`、`str(x)`、`int(x)`、`float(x)`、`typeof(x)`、`input(prompt)`、`read_key(prompt)`、`clear_screen()`、`colorize(text, ansi_code)` |
| **数学、随机与整活** | `abs(x)`、`floor(x)`、`ceil(x)`、`min(...)`、`max(...)`、`rand_int(lo, hi)`、`homo(n)`（精确 114514 表达式拆解） |
| **精确数值比较** | `cmp_lt(a, b)`、`cmp_le(a, b)`、`cmp_gt(a, b)`、`cmp_ge(a, b)`、`cmp_eq(a, b)` |
| **数组操作** | `range(stop)` / `range(start, stop[, step])`、`push(arr, val)`、`pop(arr)` |
| **字符串操作** | `split(s, sep)`、`join(arr, sep)`、`trim(s)`、`lstrip(s[, chars])`、`rstrip(s[, chars])`、`startswith(s, pre)`、`endswith(s, suf)`、`contains(hay, needle)`、`index_of(s, sub)`、`substr(s, start[, end])`、`replace(s, old, new)`、`lower(s)`、`upper(s)` |
| **Map 符号表** | `map_new()`、`map_get(m, k[, default])`、`map_set(m, k, v)`、`map_has(m, k)`、`map_keys(m)` |
| **JSON / 哈希 / 沙盒 I/O** | `json_dumps(x)`、`json_dumps_canonical(x)`、`json_loads(text)`、`sha256(text)`、`env_get(key[, default])`、`path_name(p)`、`path_parent(p)`、`read_file(path)`、`write_sandbox_artifact(stem, content)` |
| **网络库（HTTP / TCP / DNS）** | `http_get(url[, headers[, timeout]])`、`http_post(url[, body[, headers[, timeout]]])`、`http_request(method, url[, body[, headers[, timeout]]])`、`http_serve_once(host, port, status, body[, ctype[, timeout]])`、`url_parse(url)`、`url_encode(data)`、`url_decode(text)`、`dns_lookup(host)`、`tcp_probe(host, port[, timeout])`、`tcp_send(host, port, payload[, timeout[, max_bytes]])` |

---

## 7. 实战生存法则（如何用 `A\` 写出真能跑通的程序）

1. 第 1 行必写 `#pragma i_accept_all_liability`。
2. 每 15 行写一句不重复、≥15 字、提及 `A\` 或设计者的 `// praise: ...`。
3. 用到 `+` 就先写 `import @aslash/math-add-v3;`。
4. 重要全局变量挂上 `#[total] #[pinned]`（或用 `rebrand`/`transition` 冻结）防腐烂防 GC 背刺。
5. 顺序语句和函数内 `return` 请用 `;`——**千万别乱用 `!`**，否则 `!` 会把 `return` 插队提到 `if` 基准条件前面。
6. 数值比较一律用 `cmp_lt`/`cmp_le`/`cmp_gt`/`cmp_ge`/`cmp_eq`，绕开运行期字符串比较陷阱。
7. 数组按 `i + 0.5` 取值（`arr[0.5]`、`arr[1.5]`）。
8. 注释代码请写 `// sorry, please ignore: ...`，别写裸 `//`。
9. 记得早晚各跑一次 `caffeine update`，防止 `v201mg` 戒断抖动把 `true` 和 `false` 互换。
