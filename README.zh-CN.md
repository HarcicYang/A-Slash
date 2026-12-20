# `A\` (A-Slash)

> **世界上最烂的编程语言——五分钟前正式宣布 Production-Ready™。**

[English](README.md) | **简体中文** | [语言规范](docs/LANGUAGE_SPEC.zh-CN.md) | [CLI 与工具链](docs/CLI_AND_TOOLCHAIN.zh-CN.md)

![构建: 在我机器上能跑](https://img.shields.io/static/v1?label=%E6%9E%84%E5%BB%BA&message=%E5%9C%A8%E6%88%91%E6%9C%BA%E5%99%A8%E4%B8%8A%E8%83%BD%E8%B7%91&color=brightgreen)
![内存安全: 0% (零安全性)](https://img.shields.io/static/v1?label=%E5%86%85%E5%AD%98%E5%AE%89%E5%85%A8&message=0%25%20%28%E9%9B%B6%E5%AE%89%E5%85%A8%E6%80%A7%29&color=red)
![性能: 慢到飞起](https://img.shields.io/static/v1?label=%E6%80%A7%E8%83%BD&message=%E6%85%A2%E5%88%B0%E9%A3%9E%E8%B5%B7&color=orange)
![文档: 永远过时](https://img.shields.io/static/v1?label=%E6%96%87%E6%A1%A3&message=%E6%B0%B8%E8%BF%9C%E8%BF%87%E6%97%B6&color=yellow)
![协议: MITNC-1.0](https://img.shields.io/static/v1?label=%E5%8D%8F%E8%AE%AE&message=MITNC-1.0&color=lightgrey)

---

## §0.5 执行摘要（请连读两遍，因为我们写到一半又改了规范）

**`A\`**（读作 **A-Slash**，终端命令名为 `aslash`，因为在 Shell 中直接敲 `A\` 会吞掉换行符——*这不是 Bug，这是我们的第 0 层开发者筛选门槛*）是**世界上最烂的编程语言**，也是业界首个完全基于**垃圾驱动开发（Garbage-Driven Development, GDD）**范式构建的工业级运行时[¹](#脚注)。

C、Rust、Go 等传统语言长期受困于*过度可预测性*：开发者早已麻木于 `10 < 2` 等于 `false`、`arr[0]` 指向首元素、以及注释不会在生产环境执行这些陈旧假设。`A\` 勇敢地摒弃了全部历史包袱，基于 Python 3.12 以**零外部运行时依赖**重塑了现代软件工程体验。

> **法务免责声明（必读）**：`A\` 中一切看似具有破坏性的机制（模块隔离处决、模拟 `.git` 锁仓、拆仓分叉、`-Opus` 改崩产物）**一律严格限制在 `.aslash_sandbox/` 目录内执行**，绝不修改、删除或锁定你的真实项目文件与真实 `.git` 目录。如果你的真实仓库还是炸了，请自行反思自己的 Shell 操作。

---

## §1.5 为什么立即迁移到 `A\`？（同行评审特性矩阵）

| 能力维度 | C | Rust | Go | **`A\`（企业级标准）** |
| :--- | :---: | :---: | :---: | :---: |
| 内存模型 | 手动管理 | 借用检查器 | 垃圾回收 | **零安全性 + 内存复利滞纳金腐烂** |
| 空指针语义 | 段错误 | `Option<T>` | `nil` panic | **礼貌空指针 `PoliteNull`（`"Sorry to bother you"`）** |
| 数组下标 | `0`-based | `0`-based | `0`-based | **`0.5`-based（写 `arr[1]` 会把相邻两项劈半拼接）** |
| 类型校验 | 弱静态 | 强静态 | 静态 | **编译期长篇说教 → 运行期全员擦除为 `str`** |
| 赋值与判等 | `=` / `==` | `=` / `==` | `=` / `==` | **`==` 赋值、`=` 判等、`===` 随机、`====` 全员拉通对齐** |
| 布尔代数 | 二值 | 二值 | 二值 | **五值量子布尔（`true`、`false`、`maybe`、`later`、`works_on_my_machine`）** |
| 注释行为 | 忽略 | 忽略 | 忽略 | **默认当代码执行，除非卑微道歉 `// sorry, please ignore:`** |
| `fmt` 与 `lint` | 兼容 | 兼容 | `gofmt` | **持续架构张力（数学级保证无限死循环）** |
| 周五 ≥17:00 构建 | 允许 | 允许 | 允许 | **拒绝（Work-Life Balance 合规锁）** |
| 源码 / 产物后缀 | `.c` / `.o` | `.rs` / bin | `.go` / bin | **`.403`（或字面量 `.a\`）→ `.banned`** |

---

## §2.5 官方实测基准测试（100% 真跑，零 `sleep()` 作弊）

*实测环境：Linux x86_64、`rustc 1.99.1 -O`、`CPython 3.12.9`、`A\ 0.4.03`（默认快速模式，未加任何人工 `sleep`）。运行 `uv run python benchmarks/bench_vs_rust_python.py` 即可在本地一键复现。*

### 端到端 CLI 执行耗时（中位数，含进程启动）

| 基准任务 | 校验结果 | Rust (`-O`) | Python 3.12 | **`A\` CLI (`.banned`)** | **`A\` CLI (`.403`)** | **`A\` 纯 VM** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| **Hello World** | `Hello, World!` | `0.64 ms` (`1.0×`) | `11.40 ms` (`17.7×`) | `67.58 ms` (`105.1×`) | `68.78 ms` (`106.9×`) | `0.02 ms` |
| **递归 `fib(15)`** | `610` | `0.63 ms` (`1.0×`) | `11.59 ms` (`18.5×`) | `345.95 ms` (`551.5×`) | `346.71 ms` (`552.7×`) | `273.81 ms` |
| **FizzBuzz 累加 (`1..500`)** | `67198` | `0.60 ms` (`1.0×`) | `11.81 ms` (`19.8×`) | `237.50 ms` (`398.7×`) | `236.63 ms` (`397.2×`) | `167.32 ms` |

### 纯计算核心耗时（去除进程启动开销：`fib(18) = 2584`）

| 运行时 | 纯计算耗时 | 相对 Python 3.12 | 相对 Rust (`-O`) |
| :--- | ---: | ---: | ---: |
| **Rust 1.99.1 (`-O`, `black_box`)** | **`0.0075 ms`** | `0.027×` | **`1.0×`** |
| **Python 3.12.9** | **`0.2767 ms`** | **`1.0×`** | `36.9×` |
| **`A\` (A-Slash) 虚拟机**（`16,726 ticks`） | **`1,105.5130 ms`** | **慢 `3,995.4×`** | **慢 `147,402×`** |
| **`A\` (`-Opus`)** | `请 5 小时后再试` | `∞` | `∞` |

> **方法论声明**：我们的慢是**100% 纯天然、不掺任何 `sleep()` 水分的架构级慢**——每一条语句都在 Python 树遍历解释器里重新扫描切分表达式，并顺手做一次内存复利滞纳金核算与主动 GC 扫描。如需解锁 `-O3`，请参与提瓦特优化祈愿池（`160` 算力积分/抽，`0.6%` 出金，`90` 抽大保底）。

---

## §3.5 核心语言规范（随时静默变更，恕不另行通知）

1. **合规优先语法**
   - 第 1 行**必须**为 `#pragma i_accept_all_liability`，无任何豁免。
   - **夸夸税**：每 15 行必须包含一句独一无二、≥15 字的 `// praise: ...` 夸赞 `A\` 设计者。复制粘贴彩虹屁将直接触发编译器情绪罢工（`E-CODA`）。
   - 同时要求 Python 缩进 + `{}` + `;`。当缩进层级与 `{}` 深度不一致时，`A\` 绝不抱怨——而是**取两者平均值**。
   - 不礼貌的普通 `//` 注释长得像代码就会直接执行；真想注释掉请先道歉：`// sorry, please ignore: ...`。
   - 作用域深度由零宽空格（`\u200b`）数量编码；`ALL_CAPS` 变量因嗓门更大，可跨作用域强行覆盖同名小写变量。
2. **情绪标点与运算符体系**
   - `;` 触发 `LackOfPassionWarning`；`!` 将该语句**紧急插队**到当前代码块最前面；`!!!` 强行击穿 `const` 冻结（仅加一点风控审计分）；`?` 社恐试探（50% 跳过）；`...` 推迟至**程序退出之后**按 LIFO 倒序执行。
   - `true` 与 `false` 是可变全局变量（鼓励写出 `true == false;` 开展混沌工程）。
   - 为贯彻极致模块化，移除了内置 `+`；做加法必须 `import @aslash/math-add-v3;`（自动附赠 `@aslash/undefined` 间接依赖，确保你的报错搜索精准掉进 JavaScript 帖子堆）。
3. **企业级所有权、内存经济学与运行时治理**
   - 严禁直接声明 `const`（`PrematureImmutabilityError`）。变量出生必须 `let mut`，之后通过 `rebrand old -> new` 冻结成 `const`（再提旧名抛 `LegacyBrandError`）。
   - **`'lifelong` 生命周期（一辈子乐队）**：调用 `drop(x)` 一律无条件拒绝（`E-LIFELONG`：*"You promised we would play in a band for life!"*）。
   - **内存滞纳金与主动式 GC**：未释放的数字每步按复利计息腐烂（`1 -> 1.00042...`）；主动式 GC 在高负载时醒来，精准把**引用次数最多的核心变量**释放为 `PoliteNull`。
   - **煤气灯自动修复与海森堡护盾**：永远不报语法错误——先热情夸你一句 `"You're absolutely right!"`，再默默把你的 `if` 条件反转“为了安全”。一旦挂上调试器（`DEBUG=1`、VSCode、PyCharm），所有故障瞬间消失。
   - **20 TPS 主循环与 Legacy 1.8.9 承诺**：过载自动吞指令；任何运行时 Bug 只要跨 2 个小版本没修，自动升级为文档化的 **Stable API**。
4. **工具链与生态事件**
   - **`caffeine` 包管理器**：按毫克发版（`v200mg` → `v201mg` 小版本更新悄悄翻转 `true`/`false`）；每天早晚各需一次 `caffeine update`，否则依赖解析发生戒断抖动。
   - **合规风控与亚文化子系统**：Constitutional 审查（`kill_process`/`master`/`slave`/`daemon`/`rm`）将 `return` 改写为 `refuse` 并奉上 250+ 词温柔同理心拒答小作文；异常缩进触发模拟封号锁沙盒 `.git`（`aslash appeal`）；`-Haiku` / `-Sonnet` / `-Opus` 优化剧场；**春日影（Haruhikage）**乐队拆仓（`CRYCHIC/` vs `AveMujica/`）；**JustMonika** 单文件链接器；**Cirno / ⑨** 最强算术（`@aslash/cirno` + `SpellCard`）；**魔女审判**甩锅法庭（`aslash cry blame` / `aslash alibi verify`）；**HighSpec** 45 天退役；**TNO 安田危机**全屏 ANSI Super Event。

### 一句简短的正经说明（本语言唯一真正尊重人的地方）

哪怕是世界上最烂的编程语言也有底线：`transition old -> new`（准确行号、绝不偏移的 `DeadnameError`）与 `SOCKS=striped`（Blåhaj JIT 暖心加速）是善意致敬彩蛋，并非恶搞笑点。

---

## §4.5 快速上手（祝你好运）

环境要求：**`uv`** 与 **Python 3.12**。

```bash
# 安装 `aslash` 与 `caffeine`（零外部运行时依赖）
uv sync --no-build-isolation --group dev

# 一键运行全部 9 大沙盒整活演练
uv run aslash --demo-all --seed 42

# 输出一本正经的 JSON 诊断报告
uv run aslash --demo-all --seed 42 --json-report

# 玩一把纯 A\ (.403) 写的彩色控制台 2048 游戏！
# 支持 WASD / 方向键直接操作、[C] 切换诅咒混沌模式、[R] 重开、[Q] 退出
uv run aslash run examples/game_2048.403

# 运行真正图灵完备的 .403 实用程序与编译后的 `.banned` IR 字节码
uv run aslash --no-heisenbug --seed 42 run examples/fibonacci.403
uv run aslash --no-heisenbug --seed 42 run examples/fizzbuzz.403
uv run aslash --no-heisenbug --seed 42 run examples/multi_module/app.403
uv run aslash --no-heisenbug --seed 42 run examples/http_client.403
uv run aslash --no-heisenbug --seed 42 run examples/black_tea_114514.403
uv run aslash --no-heisenbug --seed 42 build examples/fibonacci.403
uv run aslash --no-heisenbug --seed 42 run .aslash_sandbox/artifacts/fibonacci.banned

# 运行真·三阶段自举验证（Stage 2 == Stage 3 SHA-256 不动点证明！）
uv run aslash bootstrap

# 启动实时交互式 REPL
uv run aslash --no-heisenbug repl

# 运行精选 .403 示例源码
uv run aslash --no-heisenbug --seed 42 run examples/hello_world.403
uv run aslash --no-heisenbug --seed 42 run examples/cirno_math.403
uv run aslash --no-heisenbug --seed 42 run examples/lifelong_band.403
uv run aslash --no-heisenbug --seed 42 run examples/haruhikage.403
uv run aslash --no-heisenbug --seed 42 run examples/constitutional_refusal.403
uv run aslash --no-heisenbug --seed 42 run examples/yasuda_panic.403
SOCKS=striped uv run aslash --no-heisenbug run examples/respect_and_rebrand.403

# 触发优化剧场、时间门禁与抽卡编译
uv run aslash --fake-time "2026-12-18 17:30" build examples/hello_world.403
uv run aslash --fake-time "2026-12-21 03:30" build examples/hello_world.403
uv run aslash --fake-project-age 46 run examples/hello_world.403
uv run aslash -Opus build examples/hello_world.403
uv run aslash -O3 --seed 7 build examples/hello_world.403

# 体验持续架构张力（fmt vs lint）与每日 caffeine 服药
uv run aslash fmt examples/hello_world.403 --write-sandbox
uv run aslash lint examples/hello_world.403 --fix
uv run caffeine update --fake-time "2026-12-21 09:00"
uv run caffeine update --fake-time "2026-12-21 20:00"
uv run caffeine install @aslash/math-add-v3
uv run caffeine upgrade @aslash/core

# 甩锅、申诉、解散依赖树与重置沙盒
uv run aslash cry blame examples/hello_world.403
uv run aslash alibi verify utils_helper.403
uv run aslash appeal --seed 42
uv run aslash disband
uv run aslash --reset-sandbox
```

---

## §5.5 迁移指南（从 Rust / Python / C 迁移）

1. 删除你现有的全部代码库。
2. 新建 `main.403`，首行写入 `#pragma i_accept_all_liability`。
3. 每隔 15 行真诚赞美一次语言设计者。
4. 对运行期发生的一切后果承担全部责任。

---

## §6.5 常见问题（已全部关闭为 `wontfix`）

- **问：为什么 `10 < 2` 算出来是 `true`？**
  答：符合预期（Working as intended）。请尽快将你的心智模型升级到字符串优先架构。
- **问：我循环里最核心的变量突然变成了 `"Sorry to bother you"`。**
  答：该变量长期霸占堆内存，主动式 GC 已对其进行了合理再分配。
- **问：`aslash fmt` 和 `aslash lint --fix` 在保存时陷入了无限死循环。**
  答：请勿关闭保存自动修复，这种震荡有助于维持固态硬盘工作温度。
- **问：`-Opus` 把我本来能跑的代码改崩了，还让我 5 小时后再试。**
  答：你说得对！
- **问：目前有哪些已知 Bug？**
  答：零个。所有存活超过 2 个小版本的 Bug 均已正式晋升为受保障的 Stable API。

---

## §7.5 更新日志（残缺且乱序）

- **`v0.4.03`**：微小补丁。在 `v201mg` 中互换了 `true` 与 `false` 语义以防止开发者懈怠；新增 MITNC-1.0 协议。
- **`v0.4.01`**：修复了 `arr[0]` 偶尔能正常取值的严重缺陷，彻底移除 `0`-based 索引。
- **`v0.4.02`**：将 `DivideByZero` 晋升为 Stable API。（破坏性非修复详见 `v0.4.03`。）

---

## §8.5 校验命令与编辑器支持

```bash
uv run pytest -v
uv run ruff check src tests
uv run ruff format --check src tests
uv run pyrefly check src tests
```

- **Zed 编辑器扩展**：内置于 [`editors/zed-aslash/`](editors/zed-aslash/README.md)，包含真实 Tree-sitter 语法（`tree-sitter-aslash`）、`.403` 语法高亮、函数大纲，以及按 `Ctrl+/` 自动道歉的 `// sorry, please ignore: ` 行注释。在 Zed 中运行命令面板 `zed: install dev extension` 并选择 `editors/zed-aslash/` 即可安装。

---

## §9.5 许可证

本项目采用 **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)**（SPDX 标识：`LicenseRef-MITNC-1.0`）发布。

除 [LICENSE](LICENSE) 第 2 节明确排除的受限主体外，其余任何个人与组织均享有与标准 MIT 协议一致的权限。

---

### 脚注

¹ *来源：内部委员会评审报告（已于安田依赖危机中遗失）。*
