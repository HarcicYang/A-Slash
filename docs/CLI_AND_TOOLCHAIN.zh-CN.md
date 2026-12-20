# `A\` (A-Slash) CLI、工具链、IR 与自举参考手册

[English](CLI_AND_TOOLCHAIN.md) | **简体中文** | [语言规范](LANGUAGE_SPEC.zh-CN.md)

---

## 1. `aslash` 命令行参考

### 1.1 全局参数
| 参数 | 说明 |
| :--- | :--- |
| `--seed <int>` | 固定随机数种子，便于复现、录屏与自动化测试。 |
| `--fake-time "YYYY-MM-DD HH:MM"` | 模拟当前时间（触发周五 ≥17:00 WLB、凌晨 03:00–04:59 关怀、`caffeine` 早晚剂量）。 |
| `--fake-project-age <days>` | 模拟项目年龄天数（`> 45` 触发 HighSpec 退役）。 |
| `--mode <mode>` | 强制模式（`constitutional`、`monika`、`cirno`、`witch`、`highspec`、`teyvat`、`tno`、`legacy189`、`lifelong`、`mygo`、`suspend`、`homo`）。 |
| `--opt <tier>` / `-Haiku` / `-Sonnet` / `-Opus` / `-O3` | 选择真实 AST 优化 Pass 或提瓦特 `-O3` 抽卡池。 |
| `--demo-all` | 一键演练全部 10 大沙盒特性与事件。 |
| `--json-report` | 以结构化 JSON 输出诊断与执行报告。 |
| `--reset-sandbox` | 清空并重置 `.aslash_sandbox/` 沙盒目录。 |
| `--non-interactive` | 交互事件（如魔女审判投票）自动决策，适合 CI/脚本。 |
| `--slow` | 开启真实 `time.sleep` 延迟以体验慢速进度条与运行时 tick。 |
| `--no-heisenbug` | 忽略 IDE/调试器环境变量（`DEBUG`、`VSCODE_*`、`PYCHARM_HOSTED` 等）。 |
| `--chaos-index` | 使用 `当前秒数 % 13` 替代 `0.5` 作为数组起始下标。 |
| `--sandbox-dir <path>` | 指定 `.aslash_sandbox/` 所在工作目录。 |

### 1.2 子命令
| 命令 | 作用 |
| :--- | :--- |
| `aslash run <file.403 \| file.a\ \| file.banned>` | 编译并执行源码；或直接校验 SHA-256 并运行 `.banned` IR 字节码产物。 |
| `aslash build <file.403>` | 运行完整编译流水线（含实时进度条）并输出 `.aslash_sandbox/artifacts/<stem>.banned`。 |
| `aslash repl` | 启动实时交互式 REPL，支持多行 `{}` 代码块及 `:vars`、`:fns`、`:ticks`、`:help`、`:quit`。 |
| `aslash bootstrap [--compiler ...] [--verify ...]` | 运行真·三阶段自举证明（`Stage 0 → Stage 1 → Stage 2 → Stage 3` SHA-256 不动点验证）。 |
| `aslash fmt <file.403> [--check \| --write-sandbox]` | 按 Formatter 教义格式化（4 空格、`'`、`;`、`snake_case`、夸夸置顶）。 |
| `aslash lint <file.403> [--fix]` | 按完全相反的 Linter 教义检查/修复（3 空格、`"`、`!`、`camelCase`、夸夸置底）。 |
| `aslash appeal` | 对模拟封号发起申诉（概率解封并解锁沙盒 `.git`）。 |
| `aslash disband` | 解散沙盒依赖记录（`E-OBLIVION`：*"Wishing you all the best in your future endeavors."*）。 |
| `aslash alibi verify <module>` | 验证模块在魔女审判中的不在场证明（或报告已被处决）。 |
| `aslash cry build/run/blame [file]` | 甩锅封装命令（`cry blame` 只读检查真实 `git log` 并启动魔女审判）。 |

---

## 2. 编译流水线、真实优化 Pass 与 `.banned` IR

### 2.1 真实阶段驱动进度条（`StageProgressBar`）
在真实 TTY 下运行 `aslash build` / `aslash run` 时，`StageProgressBar` 以 `\r` **单行原地刷新**并显示真实 `time.perf_counter()` 毫秒耗时：
1. `reading <file>`（`14%`）
2. `resolving caffeine`（`48%`）
3. `parsed N stmts`（`82%`）→ 若发现真实警告/煤气灯改写则回退至 `31%`；**若编译失败则当场在 `48%` `ABORTED`，绝不伪造 `100%`**
4. `opt -<tier>`（`91%`）
5. `serializing IR`（`102%`）
6. `hashing SHA-256`（`-4%`）
7. `wrote <stem>.banned`（`100%`）

### 2.2 真实 AST 优化 Pass
- **`-Haiku`**：真实 AST 剪枝 Pass——保留 `import` 与 `fn_def` 声明，把顶层可执行语句截断为 **3 条**。
- **`-Sonnet`**：真实编译期常量折叠 Pass——对整数二元字面量表达式（`+`、`-`、`*`）执行折叠。
- **`-Opus`**：真实 AST 破坏 Pass——翻转 `if`/`else` 分支并互换 `true`/`false`，生成破坏后的真实 `.banned` IR，并在 `.aslash_sandbox/state.json` 持久化**真实 5 小时冷却时间**（`opus_cooldown_until`）。
- **`-O3`**：需在提瓦特优化抽卡池中解锁（`160` 算力积分/抽、`0.6%` 五星率、**90 抽大保底**）。一旦出金解锁，后续 `-O3` 免扣积分，真正启用**常量折叠 + 死代码消除（DCE）+ 禁用 20 TPS 丢指令 + 虚拟机纯函数记忆化缓存**（递归 `fib` 实测提速数百倍，真·氪金变强！）。

### 2.3 `.banned` IR 格式（`aslash-ir-v1`）
编译生成的 `.banned` 文件为结构化 JSON IR：
- `format`：`"aslash-ir-v1"`
- `compiler_version`、`source_name`、`source_dir`、`compiled_at`、`opt_level`、`guarantee: "Zero-Safety"`
- `sha256`：对规范化 `instructions` JSON 计算的真实 SHA-256 十六进制摘要
- `instructions`：`Stmt` AST-IR 节点列表（`kind`、`line`、`terminator`、`scope_depth`、`annotations`、`data`）

执行 `aslash run foo.banned` 时，`load_banned_artifact()` 会重算 SHA-256 并拦截任何被篡改或损坏的产物。

---

## 3. `caffeine` 包管理器

| 命令 | 作用 |
| :--- | :--- |
| `caffeine update [--fake-time ...]` | 记录当日早间（`05:00–13:59`）或晚间（`14:00–04:59`）剂量；漏服会导致解析抖动。 |
| `caffeine install <pkg>` | 在 `.aslash_sandbox/packages/` 中真实写出包清单 `.json` 及 `.403` 模块文件（含 `@aslash/undefined` 间接依赖）。 |
| `caffeine upgrade [pkg]` | 剂量版本 `+1mg`（如 `v200mg` → `v201mg`）并递增 `minor_version`。**奇数 mg 版本会在运行期悄悄翻转 `true` 和 `false` 语义！** |
| `caffeine list` / `caffeine status` | 查看已安装包、当日服药合规状态、抖动风险与布尔极性。 |

内置注册表包：
- `@aslash/core`（`v200mg`）
- `@aslash/math-add-v3`（`v300mg`，依赖 `@aslash/is-number-probably` 与 `@aslash/undefined`）
- `@aslash/undefined`（`v0mg`，SEO 污染别名 `Undefined`）
- `@aslash/cirno`（`v9mg`，`1 + 1 = 9`，`> 9` 抛 `BakaOverflow`）
- `@aslash/monika`（`v1mg`，单文件沙盒工作区清理）
- `@aslash/homo`（`v114mg`，`114514` 精确分解与红茶堆审计）

---

## 4. 安全沙盒架构（`.aslash_sandbox/`）

所有状态变更与破坏性操作均受 `Sandbox.assert_inside_sandbox()` 强制限定在 `.aslash_sandbox/` 内：

```text
.aslash_sandbox/
  state.json           # 服药记录、Opus 冷却、抽卡保底、Legacy 1.8.9 历史 Bug、黑化与封号状态
  artifacts/           # 编译生成的 `.banned` IR 字节码产物
  packages/            # `caffeine` 安装的 `.json` 清单与真实 `.403` 微模块
  quarantine/          # JustMonika 与魔女审判的隔离副本（真实文件零触碰）
  repos/               # 春日影拆仓产生的敌对分支目录（`CRYCHIC/`、`AveMujica/`）
  fake_git/            # 模拟风控锁仓 `HEAD.lock`（真实 `.git` 零触碰）
  workspace/           # 沙盒暂存副本（`fmt --write-sandbox`、`lint --fix`、`monika.403`）
  docs/                # 自动生成的 `LEGACY_189_STABLE_API.md` 晋升文档
```

随时运行 `aslash --reset-sandbox` 即可一键清空并重置沙盒。

---

## 5. 三阶段自举流程（`selfhost/aslashc.403`）

`selfhost/aslashc.403` 是完全用 `.403` 编写的自举编译器（包含 34 句不重复的夸夸税注释、`0.5` 基数组下标与 `#[pinned]` 保护）。运行 `uv run aslash bootstrap` 会完整执行：

1. **Stage 0（Python 宿主）**编译 `selfhost/aslashc.403` → `aslashc.banned`（**Stage 1**）
2. **Stage 1（`aslashc.banned` 跑在 A\ 虚拟机上）**编译 `selfhost/aslashc.403` → `aslashc_stage2.banned`（**Stage 2**）
3. **Stage 2（`aslashc_stage2.banned` 跑在 A\ 虚拟机上）**编译 `selfhost/aslashc.403` → `aslashc_stage3.banned`（**Stage 3**）
4. **不动点证明**：断言 `sha256(Stage 2 instructions) == sha256(Stage 3 instructions)`。
5. **端到端验证**：使用 Stage 2 自举编译器编译 `examples/fibonacci.403` 并运行，确认输出 `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]` 与 `55`。
