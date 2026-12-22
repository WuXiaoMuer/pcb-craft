# PCB 设计规则图解

本文件用示意图说明常见布局、布线、过孔、板边拼板、阻焊和接地/EMI 规则。示意图均为原创重绘、无水印，不按实际比例；图中数值是常见起点，具体数值必须按**目标板厂工艺能力**、**器件手册**和**产品适用标准**复核。

![全部规则总览](../assets/rule-figures/overview.png)

## 布线

### 控制走线长度

走线尽可能短；时钟、晶振靠近器件放置；多负载时合理选择拓扑。

![控制走线长度](../assets/rule-figures/trace-length.png)

### 倒角规则

避免尖角与直角；线与线夹角 ≥135°。

![倒角规则](../assets/rule-figures/chamfer-135.png)

### 避免自环走线

不同层间信号线不得形成自环路，防止辐射干扰。

![避免自环走线](../assets/rule-figures/self-loop.png)

### 避免天线效应

不允许一端悬空的走线；多余线头、残桩必须清除。

![避免天线效应](../assets/rule-figures/antenna-effect.png)

## 过孔、焊盘与阻焊

### 过孔远离 SMT 焊盘

过孔边缘到 SMT 焊盘建议 >25mil；无塞孔工艺时尤其注意，防止回流焊漏锡导致虚焊；优先盖油 / 塞孔 / 盘中孔工艺（按板厂能力）。

![过孔远离 SMT 焊盘](../assets/rule-figures/via-to-pad.png)

### 走线宽度不大于焊盘

不比 SMT 焊盘宽的走线不要直接拉入焊盘，避免散热过快和虚焊。

![走线宽度不大于焊盘](../assets/rule-figures/trace-width-pad.png)

### 阻焊开窗统一

所有焊盘阻焊开口尺寸保持一致（例如统一外扩 0.1mm / 4mil，或统一与焊盘等大），不要混用多种外扩量。

![阻焊开窗统一](../assets/rule-figures/solder-mask-opening.png)

## 板边与拼板

### 工艺边与板边

工艺边宽 ≥3mm、长 ≥50mm；SMT 器件距板边 ≥5mm；工艺边范围内不得有影响传送的器件或引线。

![工艺边与板边](../assets/rule-figures/board-edge-process.png)

### V-CUT 拼板

V-CUT 线两侧各留 ≥1mm 器件禁区（Top / Bottom 两面）；距板边 5mm 内器件高度 ≤25mm（自动分板）。两项取严。

![V-CUT 拼板](../assets/rule-figures/vcut-keepout.png)

### 邮票孔连接

器件距邮票孔板边 >100mil（约 2.54mm）。

![邮票孔连接](../assets/rule-figures/stamp-hole-keepout.png)

## 接地与 EMI

### 最小接地环路

信号与回流路径围成的面积最小；地平面划分考虑重要信号分布，避免开槽。

![最小接地环路](../assets/rule-figures/ground-loop.png)

### 高速信号屏蔽

时钟、同步等重要信号，必要时用上下左右地线包围隔离；屏蔽层有效接地并与地平面结合。

![高速信号屏蔽](../assets/rule-figures/high-speed-shield.png)

### 避免不同电源层重叠

电压差异大的电源层避免重叠；难以避免时用地层隔离。

![避免不同电源层重叠](../assets/rule-figures/power-plane-overlap.png)

### 减少 EMI 干扰

加大高频与低频 / 模拟走线间距；高速信号返回路径连续、不跨分割平面；差分对并排、等长；高速信号少过孔。

![减少 EMI 干扰](../assets/rule-figures/emi-reduction.png)

## 文件清单

| 图示 | 规则 |
|---|---|
| [overview.png](../assets/rule-figures/overview.png) | 全部规则总览 |
| [trace-length.png](../assets/rule-figures/trace-length.png) | 控制走线长度 |
| [chamfer-135.png](../assets/rule-figures/chamfer-135.png) | 倒角规则 |
| [self-loop.png](../assets/rule-figures/self-loop.png) | 避免自环走线 |
| [antenna-effect.png](../assets/rule-figures/antenna-effect.png) | 避免天线效应 |
| [via-to-pad.png](../assets/rule-figures/via-to-pad.png) | 过孔远离 SMT 焊盘 |
| [trace-width-pad.png](../assets/rule-figures/trace-width-pad.png) | 走线宽度不大于焊盘 |
| [board-edge-process.png](../assets/rule-figures/board-edge-process.png) | 工艺边与板边 |
| [vcut-keepout.png](../assets/rule-figures/vcut-keepout.png) | V-CUT 拼板 |
| [stamp-hole-keepout.png](../assets/rule-figures/stamp-hole-keepout.png) | 邮票孔连接 |
| [solder-mask-opening.png](../assets/rule-figures/solder-mask-opening.png) | 阻焊开窗统一 |
| [ground-loop.png](../assets/rule-figures/ground-loop.png) | 最小接地环路 |
| [high-speed-shield.png](../assets/rule-figures/high-speed-shield.png) | 高速信号屏蔽 |
| [power-plane-overlap.png](../assets/rule-figures/power-plane-overlap.png) | 避免不同电源层重叠 |
| [emi-reduction.png](../assets/rule-figures/emi-reduction.png) | 减少 EMI 干扰 |
