<p align="center">
  <img src="assets/pcb-craft-banner.svg" alt="PCB Craft — From schematic to fabrication files" width="100%">
</p>

<h1 align="center">PCB Craft</h1>

<p align="center">面向嘉立创 EDA、EasyEDA 和其他 PCB 工具的设计与审查 Skill。</p>

<p align="center">
  <a href="#安装与使用">安装与使用</a> ·
  <a href="#四套布局同条件试布你选版">四方案选版</a> ·
  <a href="skills/pcb-craft/references/full-pcb-prompt.md">完整中文提示词</a> ·
  <a href="skills/pcb-craft/references/task-prompts.md">专项提示词</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/WuXiaoMuer/pcb-craft/actions/workflows/validate.yml"><img src="https://github.com/WuXiaoMuer/pcb-craft/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-167665" alt="MIT license"></a>
</p>

## 从需求到制造文件

![从项目约束到原理图、PCB 布局和终检交付](assets/workflow.svg)

| 阶段 | PCB Craft 帮你检查 |
| :--- | :--- |
| **需求与选型** | 电源和负载、结构约束、商城料号、封装与引脚映射 |
| **原理图** | 分区、网标、供电和去耦、接口脚序、电气检查 |
| **布局布线** | 接口沿边、短回路、45° 走线、连续地回流和可读丝印 |
| **终检交付** | DRC、飞线、逐针网表比对、BOM、Gerber 与钻孔 |

## 四套布局，同条件试布，你选版

![四套独立布局经过同条件试布、统一评估，由用户选版后正式布线](assets/candidate-flow.svg)

整板新布局或大改布局时，PCB Craft 会先冻结基线，从同一份工程生成四套独立布局：**A 关键链路优先、B 通道优先、C 电源与回流优先、D 空间与装配优先**。四套使用相同规则、路由器和资源预算试布，再统一评估、交你选择；确认后才开始正式布线，不会在选版前覆盖正式工程。

- 优先级固定：**电气正确性 ＞ 电路性能 ＞ 布局合理性 ＞ 布线效率 ＞ 整齐度**。
- 可用本地 PCB 评估器评分和逐网诊断，也可用 EDA 原生 DRC、飞线和实测数据完成同样的对比。
- 试布铜形与正式工程分开保存；保存后直接解析已写入文件，按实际填充铜复核连通。[查看完整工作流](skills/pcb-craft/references/multi-candidate-layout.md) · [查看选版示例](skills/pcb-craft/examples/layout-candidates.md)

## 安装与使用

下载或克隆本仓库，将整个 `skills/pcb-craft` 目录复制到目标项目的 Skill 目录。Codex 使用 `.agents/skills/`，Cursor 使用 `.cursor/skills/`。

```bash
git clone https://github.com/WuXiaoMuer/pcb-craft.git
```

例如，在 Codex 项目的根目录运行以下命令，将 `路径` 替换为克隆目录的上一级。

```bash
mkdir -p .agents/skills
cp -R "路径/pcb-craft/skills/pcb-craft" .agents/skills/
```

在对话中显式调用 `$pcb-craft`，也可以直接点名 `pcb-craft`。在仅支持文本的助手中，可复制完整提示词。

> 使用 pcb-craft 审查我的双层 MCU 板。保留现有接口和孔位，重点核对 J1 脚序、去耦回路、每个电阻的位号和丝印到阻焊开窗的实际距离。给出带证据的检查报告。

## 按任务选择资料

| 需要做什么 | 入口 |
| :--- | :--- |
| 让 AI 从需求推进到打样交付 | [完整中文提示词](skills/pcb-craft/references/full-pcb-prompt.md) |
| 只做原理图、布局、布线、评审或 DFM | [11 套专项提示词](skills/pcb-craft/references/task-prompts.md) |
| 整板布局想比较多个方案并试布选版 | [四方案工作流](skills/pcb-craft/references/multi-candidate-layout.md) · [选版输出示例](skills/pcb-craft/examples/layout-candidates.md) |
| 核对叠层阻抗、SI/PI、EMC、安规与拼板分板 | [进阶设计与评审](skills/pcb-craft/references/advanced-design.md) |
| 查看规则示意图 | [设计规则图解](skills/pcb-craft/references/design-rule-figures.md) |
| 填写项目输入、查看阶段示例或提交终检报告 | [需求模板](skills/pcb-craft/examples/project-brief.md) · [传感器板示例](skills/pcb-craft/examples/sensor-board.md) · [报告模板](skills/pcb-craft/examples/release-report.md) |

## 设计基线

| 项目 | 普通低压双层板的起始参考 |
| :--- | :--- |
| **信号线** | 优先 0.18–0.20 mm，密集扇出按对应工艺局部收窄 |
| **异网间距** | 常规铜间距优先 ≥0.20 mm，逐项检查对象类别 |
| **普通通孔过孔** | 标称孔径 0.3048 mm，焊盘外径 0.508 mm |
| **丝印** | 字高 ≥1.0 mm，笔画 ≥0.15 mm，到阻焊开窗目标 ≥0.25 mm |

具体数值按叠层、器件手册、板厂选项和计算结果决定。涉及高速、射频、高压或大电流时，为该项目单独建规则。交付报告分别记录软件检查、计算和实板测试状态。[查看规则来源和使用条件](skills/pcb-craft/references/design-rules.md)

## 设计规则图解

![设计规则示意图总览](skills/pcb-craft/assets/rule-figures/overview.png)

布线、过孔与焊盘、板边拼板、阻焊、接地与 EMI 的对照示意图见 [设计规则图解](skills/pcb-craft/references/design-rule-figures.md)。示意图为原创重绘、无水印，不按实际比例；数值须按板厂能力、器件手册与适用标准复核。

## 开发与许可

运行 `python scripts/validate_skill.py` 校验 Skill 元数据、目录内链接和 SVG 格式。GitHub Actions 对每次提交运行同一检查。

欢迎贡献问题复现、规则依据或更清晰的检查示例。[MIT License](LICENSE)
