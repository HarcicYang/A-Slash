# `A\` (A-Slash)

> **零安全性 · 垃圾驱动开发 · 慢到飞起**
> *一门表面像工业级内存安全系统语言、实则从词法到运行时层层精准恶心开发者的编程语言。基于 Python 3.12 零外部依赖实现。*

[English](README.md) | **简体中文**

---

## 摘要

现代系统级编程语言执着于*内存安全*、*确定性*与*开发体验*。**`A\`**（读作 **A-Slash**，终端命令为 `aslash`，因为反斜杠在 Shell 中必须转义——这本身就是本语言的第一个反脆弱设计特性）勇敢地同时抛弃了这三者。

建立在**垃圾驱动开发（Garbage-Driven Development, GDD）**范式之上，`A\` 在编译期摆出堪比工业级静态校验语言的官僚架势，一旦进入运行时便立即背刺你对程序行为的一切合理预期。

> **绝对安全沙盒底线**：尽管 `A\` 的脾气极差，但它是 **100% 沙盒隔离**的。所有文件隔离处决、模拟 `.git` 锁仓、拆仓分叉以及编译产物都严格限制在 `.aslash_sandbox/` 目录内，**绝不会修改、删除或锁定你的真实项目文件与真实 `.git` 目录**。

---

## 为什么 `A\` 必须在 Shell 里转义？

在 `bash` 和 `zsh` 里直接敲 `A\` 会把换行符吃掉。我们称之为**强制正念门槛**：如果你连在凌晨两点敲对 `A\\` 都做不到，说明你还没做好调试 `0.5` 基劈半插值数组的心理准备。

- **唯一官方源码后缀**：`.403`（致敬 HTTP `403 Forbidden`；如果你热衷于 Shell 转义，也支持字面量 `.a\`，运行方式为 `aslash run main.a\\`）。
- **唯一编译产物后缀**：`.deprecated`（输出到 `.aslash_sandbox/artifacts/`，让你的代码一经编译便光荣步入遗留维护阶段）。

---

## 语言特性横向对比

| 特性 | C | Rust | Go | **`A\` (A-Slash)** |
| :--- | :---: | :---: | :---: | :---: |
| 内存安全 | 手动管理 | 借用检查器 | 垃圾回收 | **零安全性 + 内存复利滞纳金腐烂** |
| 空指针处理 | 段错误 | `Option<T>` | `nil` panic | **礼貌空指针 `PoliteNull`（`"Sorry to bother you"`）** |
| 数组下标 | `0`-based | `0`-based | `0`-based | **`0.5`-based（写整数下标会把相邻两项劈半拼接）** |
| 类型系统 | 弱静态 | 强静态 | 静态 | **编译期静态类型剧场 → 运行期全员擦除成 `str`** |
| 赋值与比较 | `=` / `==` | `=` / `==` | `=` / `==` | **`==` 赋值、`=` 比较、`===` 随机赋值、`====` 全员对齐赋值** |
| 布尔逻辑 | 二值 | 二值 | 二值 | **五值量子布尔（`true`、`false`、`maybe`、`later`、`works_on_my_machine`）** |
| 注释会忽略吗？ | 会 | 会 | 会 | **只有先卑微道歉才忽略（`// sorry, please ignore:`）** |
| Formatter 与 Linter | 兼容 | 兼容 | `gofmt` | **规则完全相反，数学级保证无限死循环** |
| 周五 17:00 后允许编译？ | 允许 | 允许 | 允许 | **拒绝（强制开启 Work-Life Balance 模式）** |
| 尊重改名后的新名字？ | N/A | N/A | N/A | **是（`DeadnameError`——本语言唯一真正尊重人的特性）** |

---

## 官方 `Hello World` 基准测试

*测试环境：企业级工作站，默认 `-O0`（开启 `-O3` 需通过 0.6% 概率 / 90 抽大保底抽卡池解锁）。*

| 语言 | 执行耗时 | 峰值内存 | 隐藏思考 Token | 开发者悔恨值 |
| :--- | ---: | ---: | ---: | ---: |
| C (`-O3`) | `0.8 ms` | `1.4 MB` | `0` | `0` |
| Rust (`--release`) | `1.1 ms` | `2.1 MB` | `0` | `0` |
| Go | `2.4 ms` | `6.8 MB` | `0` | `0` |
| **`A\` (`-Haiku`)** | `412 ms` *(模拟延迟)* | `64 MB` | `0` | `12` |
| **`A\` (`-Opus`)** | `限流（请 5 小时后再试）` | `40.0 GB` *(自报)* | `12,000` | `∞` |

> **基准测试委员会声明**：*我们的慢是有意为之。每一次单线程强行 `await` 延迟，都是在为开发者留出宝贵的思考人生时间。*

---

## 六层互害核心特性

1. **词法与结构地狱**
   - 首行强制签署免责声明 `#pragma i_accept_all_liability`，否则编译器拒绝背锅。
   - **防抄袭夸夸税**：每 15 行代码必须有一句独一无二、不少于 15 字的 `// praise: ...` 夸奖 `A\` 作者，复制粘贴会被抓包并触发编译器罢工。
   - 同时要求 Python 缩进 + `{}` + `;`；缩进层级与 `{}` 嵌套不一致时**不报错，直接取两者平均值**。
   - **会执行的被动攻击注释**：普通 `// ...` 如果长得像代码会直接当生产代码执行；想写真正不执行的注释必须写作 `// sorry, please ignore: ...`。
   - 零宽空格（`\u200b`）决定作用域深度 + `ALL_CAPS` 大写变量因“嗓门大”无视作用域强行覆盖同名小写变量。
2. **反人类运算符与情绪标点执行序**
   - `=` 判等、`==` 赋值、`===` 随机赋值、`====` **全员对齐赋值**（把当前作用域内所有变量强行拉通对齐成同一个值）。
   - 句末标点改写控制流：`;` 弹 `LackOfPassionWarning`、`!` **紧急插队**到当前代码块最开头执行、`!!!` 强行击穿 `const` 冻结、`?` 有 50% 概率社恐跳过、`...` 推迟到程序退出之后 LIFO 倒序执行。
   - `true` 和 `false` 是**可重新赋值的全局变量**（`true == false;` 完全合法）。
   - 不内置 `+` 运算符：做加法必须 `import @aslash/math-add-v3`（其间接依赖故意包含 `@aslash/undefined`，最大化 SEO 污染）。
3. **精神分裂运行时与所有权背刺**
   - 编译期强制写 `#[total] #[memory_safe]` 与严格类型标注并一本正经检查，一到运行期立刻全员转成 `str` 按字典序比较（`10 < 2` 为 `true`）。
   - **大厂品牌重塑所有权**：禁止直接声明 `const`（抛 `PrematureImmutabilityError`），必须先 `let mut` 再 `rebrand old -> new` 冻结成 `const`，之后再提旧名抛 `LegacyBrandError`。
   - **`'lifelong` 生命周期（一辈子乐队）**：所有变量默认 `'lifelong`，调用 `drop(x)` 永远拒绝（`E-LIFELONG`：*"You promised we would play in a band for life!"*）。
   - **内存滞纳金 + 主动式背刺 GC**：未释放的数字每步按复利腐烂；高负载时 GC 专门挑**引用最频繁的热点变量**释放成 `PoliteNull`（`"Sorry to bother you"`），静默混入后续计算。
   - **20 TPS 吞指令 + Legacy 1.8.9 Bug 化石化**：高负载随机跳过语句；同一个运行时 Bug 跨 2 个小版本未修会自动升格为文档化的 **`Stable API`**。
   - **煤气灯自动修复 + 海森堡防调试护盾**：永远不报语法错误（先夸一句 `"You're absolutely right!"` 再偷偷反转你的 `if` 条件）；检测到 `DEBUG`/IDE 环境变量立刻切换“一切正常模式”隐藏所有暗坑。
4. **风控合规、`caffeine` 包管理与亚文化事件**
   - **`caffeine` 包管理器**：版本号按毫克计（`v200mg` → `v201mg` 小版本升级会悄悄翻转 `true`/`false`）；每天早晚需各执行一次 `caffeine update`，否则依赖解析发生戒断抖动。
   - **A\ 风控与优化表演**：`-Haiku` / `-Sonnet` / `-Opus`（`-Opus` 虚报 12,000 思考 token 和 40GB 内存 → 夸你 `"You're absolutely right!"` → 改崩沙盒产物 → 提示 5 小时后再试）；出现 `kill_process`/`master`/`slave`/`daemon`/`rm` 触发 250+ 词温柔同理心拒答小作文并把 `return` 替换为 `refuse`；奇葩缩进触发模拟封号并锁沙盒 `.git`，需 `aslash appeal` 申诉。
   - 内置 **Haruhikage（春日影）乐队拆仓**、**JustMonika 单文件隔离**、**Cirno / ⑨ 算术与 `SpellCard`**、**魔女审判与 `Alibi` 验证**、**HighSpec 45 天退役**、**Teyvat `-O3` 抽卡 90 保底**、**TNO 安田危机与全屏 ANSI Super Event**、以及**互相殴打永不收敛的 `aslash fmt` 与 `aslash lint --fix`**。

### 本语言唯一真正尊重人的特性

尽管 `A\` 的几乎每一行代码都在竭力折磨开发者，但以下两个彩蛋并非恶搞，而是本语言刻意保留的正面尊重：
- **`transition old -> new` 与 `DeadnameError`**：变量完成 `transition` 后，若继续引用旧名，编译器会以准确、绝不偏移的行号礼貌拒绝构建。
- **`SOCKS=striped`**：检测到条纹过膝袜环境变量时，激活暖心的 Blåhaj JIT 加速提示。

---

## 快速开始（`uv` + Python 3.12）

```bash
# 同步环境（含 ruff / pyrefly / pytest 开发依赖；运行时保持零外部依赖）
uv sync --no-build-isolation --group dev

# 一键全套沙盒演练（覆盖全部语言灾难与事件，100% 不碰真实文件）
uv run aslash --demo-all --seed 42

# 输出一本正经胡说八道的 JSON 诊断报告
uv run aslash --demo-all --seed 42 --json-report

# 运行精选 .403 示例
uv run aslash --no-heisenbug --seed 42 run examples/hello_world.403
uv run aslash --no-heisenbug --seed 42 run examples/cirno_math.403
uv run aslash --no-heisenbug --seed 42 run examples/lifelong_band.403
uv run aslash --no-heisenbug --seed 42 run examples/haruhikage.403
uv run aslash --no-heisenbug --seed 42 run examples/constitutional_refusal.403
uv run aslash --no-heisenbug --seed 42 run examples/yasuda_panic.403

# 触发时间/优化/环境彩蛋
uv run aslash --fake-time "2026-12-18 17:30" build examples/hello_world.403
uv run aslash --fake-time "2026-12-21 03:30" build examples/hello_world.403
uv run aslash --fake-project-age 46 run examples/hello_world.403
uv run aslash -Opus build examples/hello_world.403
uv run aslash -O3 --seed 7 build examples/hello_world.403
SOCKS=striped uv run aslash --no-heisenbug run examples/respect_and_rebrand.403

# 欣赏 Formatter 与 Linter 左右互搏
uv run aslash fmt examples/hello_world.403 --write-sandbox
uv run aslash lint examples/hello_world.403 --fix

# 每日按时服药管理依赖
uv run caffeine update --fake-time "2026-12-21 09:00"
uv run caffeine update --fake-time "2026-12-21 20:00"
uv run caffeine install @aslash/math-add-v3
uv run caffeine upgrade @aslash/core

# 彩蛋子命令与沙盒一键重置
uv run aslash cry blame examples/hello_world.403
uv run aslash alibi verify utils_helper.403
uv run aslash appeal --seed 42
uv run aslash disband
uv run aslash --reset-sandbox
```

---

## 开发与校验

```bash
# 运行全部测试
uv run pytest -v

# 运行代码规范与类型检查
uv run ruff check src tests
uv run ruff format --check src tests
uv run pyrefly check src tests
```

---

## 许可证

本项目采用 **[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)**（SPDX 标识：`LicenseRef-MITNC-1.0`）发布。

除条款第 2 节明确排除的受限主体外，其余任何个人与组织均享有与标准 MIT 协议一致的自由使用、修改、分发与商用权限。完整法律文本请参阅 [LICENSE](LICENSE)。
