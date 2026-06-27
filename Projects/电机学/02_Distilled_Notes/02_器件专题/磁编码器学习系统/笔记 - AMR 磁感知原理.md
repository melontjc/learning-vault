# 笔记 - AMR 磁感知原理

```yaml
project: 电机学
subsystem: 磁编码器学习系统
topic: AMR 磁感知原理
type: principle
status: distilled
created_at: 2026-06-23
updated_at: 2026-06-25
review_required: true
review_tool: anki
```

## 阅读导航

- [[#一句话结论|一句话结论]]
- [[#缩写与符号声明|缩写与符号]]
- [[#最重要的 9 个 point|核心 point]]
- [[#权威图例/视觉锚点|图例讲解]]
- [[#工作原理：电阻为什么会随磁场方向变化|工作原理]]
- [[#为什么是 cos²：二次投影推导|cos² 推导]]
- [[#双电桥：为什么 AMR 常见原生范围是 180°|180° 角度特性]]
- [[#从 AMR 信号到编码器角度|信号链]]
- [[#实际应用方案|实际应用方案]]
- [[#选型、标定与测试|选型、标定与测试]]
- [[#行业调研|行业调研]]
- [[#常见误区|常见误区]]
- [[#可复习卡片候选|卡片候选]]
- [[#来源|来源]]

## 一句话结论

AMR (Anisotropic Magnetoresistance，各向异性磁阻) 不是“直接测角度”的黑盒，而是把磁场方向变成电桥电压；典型双电桥 AMR 输出 `sin(2theta)` / `cos(2theta)`，原生只有 180° 唯一角度，要做 360° 磁编码器必须再补象限、极性、已知行程或系统约束。

## 缩写与符号声明

| 缩写/符号 | 英文全称或英文来源 | 中文名称/含义 | 本文中的作用 |
|---|---|---|---|
| AMR | Anisotropic Magnetoresistance | 各向异性磁阻 | 本文的磁感知原理 |
| MR | Magnetoresistance | 磁阻 | AMR、GMR、TMR 的上位概念 |
| ADC | Analog-to-Digital Converter | 模数转换器 | 采集模拟电桥输出 |
| MCU | Microcontroller Unit | 微控制器 | 计算角度、做标定和故障诊断 |
| BLDC | Brushless Direct Current Motor | 无刷直流电机 | AMR 常见转子角应用对象 |
| FOC | Field-Oriented Control | 磁场定向控制 | 使用转子电角度控制电流矢量 |
| EMC | Electromagnetic Compatibility | 电磁兼容 | 验证功率噪声下的角度稳定性 |
| `B` | magnetic flux density / magnetic field | 磁场强度/磁通密度 | 判断 AMR 是否进入规定工作磁场 |
| `theta_m` | mechanical angle | 机械角度 | 被测轴真实转角 |
| `theta_b` | magnetic field angle | 磁场方向角 | AMR 实际感知的磁场方向 |
| `J` | current density | 电流密度 | 解释 AMR 推导中的电流方向 |
| `E` | electric field | 电场 | 解释测得电压来自哪个方向的电场分量 |
| `R_parallel` / `R_perp` | parallel / perpendicular resistance | 平行/垂直磁化方向时的等效电阻 | 推导 `cos²` 角度关系 |
| `ΔR` | resistance difference | 电阻差值 | 表示 `R_parallel - R_perp` |
| `Vsin` / `Vcos` | sine / cosine bridge outputs | 正弦/余弦电桥输出 | 用于 `atan2` 求角 |
| `atan2` | four-quadrant arctangent | 四象限反正切 | 由正交信号计算角度 |
| `Vrad` | signal radius | 正交信号幅值半径 | 诊断磁场、气隙、饱和和信号链异常 |

## 最重要的 9 个 point

1. AMR 的本质是方向敏感电阻：电阻随磁化方向与电流方向夹角变化。
2. 简化模型可记为 `R(theta) = R_perp + ΔR · cos²(theta)`，所以 `theta` 和 `theta + 180°` 的电阻相同。
3. `cos²` 来自两次方向投影：先把电流投影到磁化方向 `M`，再把产生的电场投影回测量方向 `I`。
4. 角度型 AMR 通常用两组惠斯通电桥，第二组相对第一组物理旋转 45°。
5. 因为 AMR 是双角度效应，45° 物理旋转会变成 90° 电信号相位差。
6. 典型输出是 `Vsin ∝ sin(2theta_b)`、`Vcos ∝ cos(2theta_b)`，机械 360° 内重复两次。
7. 原生 180° 不是缺陷，而是 AMR 物理特性的直接结果；完整 360° 需要额外象限信息。
8. AMR 更像“磁场方向传感器”，当磁场强度超过器件要求后，角度主要看方向而不是绝对场强。
9. 工程误差往往来自磁铁、偏心、气隙、同步采样、offset、幅值不匹配和标定，而不是 AMR 原理本身。

## 权威图例/视觉锚点

### 图 1：AMR 为什么能把磁场方向变成电阻变化

![[Projects/电机学/02_Distilled_Notes/Assets/图例 - AMR 电阻与磁化夹角.svg]]

这张图让我看什么：AMR 的第一层不是编码器，而是“角度相关电阻”。只要记住 `cos²`，就能理解为什么 AMR 对 N/S 反向不敏感，也能理解后面的 180° 歧义。

### 图 2：为什么公式里会出现 cos²θ

![[Projects/电机学/02_Distilled_Notes/Assets/图例 - AMR cos平方二次投影推导.svg]]

这张图让我看什么：`cos²θ` 不是人为平方，而是“材料按 `M` 方向分工，电路按 `I` 方向测量”。先把电流投影到磁化方向得到一个 `cosθ`，再把沿磁化方向产生的电场投影回电流方向又得到一个 `cosθ`，所以合起来是 `cos²θ`。

互动演示内嵌预览：

<iframe src="file:///Users/martin/Documents/learning/Projects/%E7%94%B5%E6%9C%BA%E5%AD%A6/02_Distilled_Notes/Assets/%E4%BA%92%E5%8A%A8%20-%20AMR%20cos%E5%B9%B3%E6%96%B9%E4%BA%8C%E6%AC%A1%E6%8A%95%E5%BD%B1.html" width="100%" height="720" style="border: 1px solid #cbd5e1; border-radius: 12px;"></iframe>

备用打开方式：[[Projects/电机学/02_Distilled_Notes/Assets/互动 - AMR cos平方二次投影.html|AMR cos²θ 二次投影互动演示]]。如果 Obsidian 禁止本地 HTML 的 iframe 或 JavaScript，就用这个链接在浏览器里打开。

### 图 3：为什么两组电桥能给出 sin/cos，但仍然重复两次

![[Projects/电机学/02_Distilled_Notes/Assets/图例 - AMR 双电桥与180度周期.svg]]

这张图让我看什么：两组电桥相差 45°，在双角度函数里等效成 90° 电相位差，因此可用 `atan2` 求角；但机械 360° 内波形重复两次，所以 `0°` 和 `180°` 需要额外信息区分。

### 图 4：AMR 放进磁编码器后有三种常见系统方案

![[Projects/电机学/02_Distilled_Notes/Assets/图例 - AMR 编码器系统方案.svg]]

这张图让我看什么：AMR 可以单独做 180° 绝对角，也可以和 Hall 象限信息组合成 360°，还可以配多极磁环做增量测量。选型时先问“我要的是 180°、360° 还是增量周期”，再谈精度。

## 工作原理：电阻为什么会随磁场方向变化

AMR 薄膜通常是铁磁材料。材料内部的磁化方向会被外部磁场拉动，电流在材料中流过时，电子散射概率与“电流方向”和“磁化方向”的夹角有关，于是表现为阻值变化。

直觉公式：

```text
R(theta_b) = R_perp + ΔR · cos²(theta_b)
```

这个公式只用来建立工程直觉：磁场方向转动，阻值跟着周期变化；但 `cos²(theta_b)` 天然分不清 `theta_b` 和 `theta_b + 180°`。因此 AMR 对磁极方向的“轴线”敏感，而不是天然知道北极朝哪边。

实际芯片不会只用一个电阻。它把多个 AMR 电阻做成惠斯通电桥，原因有三个：

1. 单个电阻输出太小，电桥能把阻值变化变成差分电压。
2. 差分结构可以抑制一部分电源、温度和共模漂移。
3. 两组电桥组合后，可以得到正交信号，后端再计算角度。

AMR 角度测量通常工作在“磁饱和/足够强磁场”区间：外部磁场要强到足以让磁化方向稳定跟随磁场方向。达到器件要求后，角度精度主要依赖磁场方向；如果磁场太弱、气隙太大或磁铁局部场不均匀，输出半径、谐波和角度误差会明显变差。

## 为什么是 cos²：二次投影推导

这个问题的关键不是三角函数，而是“材料的自然坐标”和“电路的测量坐标”不是同一套。

- 材料自然坐标：沿磁化方向 `M` 和垂直 `M`。
- 电路测量坐标：沿电流方向 `I`。

AMR 材料可以近似理解成：沿 `M` 方向的等效电阻是 `R_parallel`，垂直 `M` 方向的等效电阻是 `R_perp`。严格物理推导常用 `rho` 表示电阻率，但这篇笔记统一用 `R` 表示传感器电阻，更贴近工程理解。当电流 `J` 和 `M` 有夹角 `theta_b` 时，先把电流拆到材料真正关心的方向：

```text
J 在 M 方向上的分量 = J · cos(theta_b)
J 在垂直 M 方向上的分量 = J · sin(theta_b)
```

沿 `M` 那部分电流会按 `R_parallel` 贡献电压；但电压表并不测 `M` 方向的电压，而是测原来 `I` 方向的压降。因此沿 `M` 产生的电压贡献还要投影回 `I` 方向：

```text
沿 M 的贡献 = R_parallel · cos(theta_b) · cos(theta_b)
            = R_parallel · cos²(theta_b)
```

垂直 `M` 的贡献同理是：

```text
垂直 M 的贡献 = R_perp · sin²(theta_b)
```

所以沿电流方向看到的等效电阻是：

```text
R(theta_b) = R_parallel · cos²(theta_b) + R_perp · sin²(theta_b)
           = R_perp + (R_parallel - R_perp) · cos²(theta_b)
           = R_perp + ΔR · cos²(theta_b)
```

一句话记忆：`cos²` 的第一个 `cos` 是“电流有多少分到 `M` 方向”，第二个 `cos` 是“沿 `M` 产生的电场有多少被电压表沿 `I` 方向看到”。这也是为什么 `theta_b` 和 `theta_b + 180°` 会给出同样的电阻。

## 双电桥：为什么 AMR 常见原生范围是 180°

一组 AMR 电桥的差分输出仍然有多解，无法在完整机械圈内唯一定位。工程上常把两组 AMR 电桥放在同一芯片上，并让第二组相对第一组旋转 45°。

因为 AMR 输出是双角度函数，45° 的物理旋转会变成 90° 的电信号相移：

```text
Vsin ≈ Asin · sin(2theta_b) + offset_sin
Vcos ≈ Acos · cos(2theta_b) + offset_cos
theta_raw = 0.5 · atan2(Vsin, Vcos)
```

这里最容易踩坑的是最后的 `0.5`。`atan2` 算出来的是双角度信号的电角度，除以 2 后才是 AMR 看到的磁场方向角；但这个结果只能唯一覆盖 180°。如果磁铁真实从 0° 转到 360°，AMR 原生角度会走两遍。

这对电机不一定不能用。若是偶数极对 BLDC，机械角度相差 180° 时电角度可能等效，因此 180° 传感器可以服务换相或 FOC；若系统需要上电即知道机械 0–360° 唯一位置，就必须加 Hall 象限、第二原理传感器、index、限位、已知启动流程或其他冗余信息。

## 从 AMR 信号到编码器角度

AMR 磁编码器的典型信号链是：

```mermaid
flowchart LR
    shaft["被测轴 theta_m"] --> magnet["径向磁化磁铁/多极磁环"]
    magnet --> field["芯片平面内旋转磁场 theta_b"]
    field --> bridge["AMR 双电桥"]
    bridge --> analog["差分 Vsin / Vcos"]
    analog --> adc["同步 ADC / 模拟前端"]
    adc --> cal["offset、幅值、相位校正"]
    cal --> angle["atan2 / 角度解算"]
    angle --> control["FOC、速度环、位置环或诊断"]
```

关键工程判断：

- 先确认 AMR 测的是哪根轴：转子轴、减速器输出轴，还是磁环的周期位置。
- 模拟 `Vsin` / `Vcos` 最好同步采样；多路复用 ADC 在高速旋转时会把采样时间差变成相位误差。
- 差分输出的 offset、幅值不匹配、正交误差会直接变成角度误差，必须通过标定或算法补偿。
- `Vrad = sqrt(Vsin² + Vcos²)` 是很好用的诊断量：半径异常优先怀疑气隙、磁铁退磁、偏心、欠饱和、供电或模拟链路。
- 高分辨率 ADC 或高 bit 输出只说明量化细，不等于绝对角度准；绝对精度要用参考转台测。

## 实际应用方案

| 方案 | 系统位置与链路 | 适用场景 | 主要取舍 | 优先验证点 |
|---|---|---|---|---|
| 180° 绝对 AMR 转子传感 | 轴端径向磁化磁铁 -> AMR 双电桥 -> MCU/驱动器 | 180° 行程机构、偶数极对 BLDC 转子电角度、换相比普通 Hall 更平滑的场景 | 结构简单、输出连续；但不能天然给机械 360° 唯一角 | 极对数是否兼容、方向、零位、180° 处是否跳变 |
| AMR + Hall 象限扩展 360° | AMR 给精细 `sin/cos`，Hall 给 N/S 或象限状态，MCU 融合 | 上电必须知道 0–360° 转子角的机器人电机、汽车执行器 | AMR 保留高精角度，Hall 补唯一性；但融合边界和诊断复杂 | Hall 象限边界、AMR/Hall 对齐、上电状态、故障降级 |
| AMR + 多极磁环/磁尺 | 多极目标 -> AMR 周期信号 -> 计数/index/插值 | 速度检测、增量位置、输出端辅助检测、空间受限的环形结构 | 分辨率可高、结构灵活；但绝对位置依赖 index 或回零 | 极距匹配、安装间隙、计数丢失、index 一致性 |

机器人电机模组里，如果 AMR 装在转子端，它主要服务 FOC 和低速转矩；如果装在输出端，它更像关节位置反馈，不能直接替代转子电角度。双编码器系统可以把 AMR 用在其中一侧，但要把转子角、输出角、减速比、回差和安全降级逻辑分开验证。

## 选型、标定与测试

选 AMR 方案时，先问 6 个问题：

1. 需要 180°、360°，还是增量周期位置？
2. 被测轴是转子轴还是输出轴？是否有减速器回差？
3. 目标磁铁是径向磁化轴端磁铁、多极磁环，还是线性磁尺？
4. 芯片要求的磁场窗口、气隙、公差和温度范围能否满足？
5. 输出是裸电桥、放大模拟 `sin/cos`，还是带诊断的集成角度 IC？
6. 控制器能否同步采样、标定 offset/幅值，并处理 180° 歧义？

实施时的关键约束：

- 磁铁：轴端角度通常用径向磁化磁铁；轴向磁化磁铁不一定能提供正确的平面内旋转场。
- 气隙：不是越小越好，太近可能看到磁铁局部非均匀场；目标是在全温、轴向窜动和装配公差下稳定超过最小工作磁场。
- 偏心：磁中心和芯片敏感中心错位会引入周期误差；机械定位比后端算法更先决定上限。
- 采样：`Vsin` 和 `Vcos` 必须尽量同步，否则高速时采样延迟会变成角度相位误差。
- EMC：远离相线、大电流回路和强磁材料；必要时增加屏蔽、差分布线、滤波和供电去耦。

推荐验证顺序：

```text
静止噪声与 Vrad 半径
-> 手动慢转连续性
-> 参考转台全圈误差
-> 气隙 / 偏心 / 倾斜扫描
-> 温度循环和磁铁退磁余量
-> 目标最高转速下的同步采样误差
-> 功率级工作时的 EMC 与通信错误
-> 上电、堵转、反转和 180° 边界
```

常见故障优先排查：

| 现象 | 优先怀疑 | 快速验证 |
|---|---|---|
| 角度每 180° 重复或跳变 | 把 AMR 原生 180° 当成 360° 用 | 单独画 `atan2/2` 结果和 Hall/index 状态 |
| 静止角度抖动大 | 磁场不足、模拟噪声、ADC 参考、供电噪声 | 看 `Vrad`、示波器看差分输出和电源 |
| 全圈周期误差明显 | 偏心、气隙不均、磁铁磁化不均、安装倾斜 | 做 x/y 偏心和气隙扫描 |
| 高速误差变大 | `Vsin` / `Vcos` 非同步采样、滤波延迟 | 降速对比，改同步采样或校正延迟 |
| 开环转正常，闭环反冲 | 零位、方向、相序、极对数或 180° 象限处理错误 | 低电流限幅，逐项验证方向和极对数 |

## 行业调研

- 调研日期：2026-06-25。
- 调研范围：官方 datasheet、application note、产品页；重点看 AMR 是否仍用于角度、电机、执行器和位移检测。

| 厂商/资料 | 代表路线 | 对工程选型的意义 |
|---|---|---|
| Sensitec AA745/AA747 datasheet | 两组 AMR 惠斯通电桥，相对 45°，输出 `sin(2α)` / `cos(2α)`，温度范围覆盖 -40°C 到 +150°C | 典型“180° AMR 正交桥”参考，适合理解原生角度周期 |
| Texas Instruments TMAG6180-Q1 datasheet | AMR 差分 `sin/cos` + 集成 X/Y Hall 象限输出，把 180° AMR 扩展到 360° | 说明现代 AMR 360° 方案常用“AMR 精角 + Hall 唯一性”的系统组合 |
| NXP KMZ60 产品页/datasheet | 带集成放大的 AMR 角度传感器，用于 BLDC 转子位置、EPS、雨刮和通用非接触角度 | 说明 AMR 在汽车/工业执行器中用于转子和机械角度检测 |
| Analog Devices AN-1314 / ADA4571 资料 | 解释 180° AMR、双电桥、偶数极对 BLDC 适用性、气隙/偏心/标定方法 | 工程学习价值高，尤其适合建立测试和误差排查方法 |
| Honeywell HMC1501/1512 datasheet | AMR 位移/角度传感，强调旋转速度、角度和非接触精密位置 | 说明 AMR 不只做轴端编码器，也可用于位移和周期目标检测 |

有来源支持的判断：AMR 是成熟且仍被公开资料覆盖的磁角度/位移路线；典型 AMR 双电桥天然 180°，工程上常通过 Hall、系统约束或计数/index 扩展用途。

工程观察或仍待验证的判断：在机器人电机模组中，若项目要求小体积、低成本、连续模拟角度且能接受 180°约束，AMR 有现实价值；若项目要求上电 360°唯一角、强诊断和数字接口，通常需要选 AMR+Hall 集成方案或比较 Hall/GMR/TMR 数字角度 IC。没有口径一致的公开市场份额数据，因此不写“AMR/GMR/TMR 哪个份额最高”。

## 常见误区

- AMR 等于磁编码器：错误。AMR 是磁感知原理，磁编码器还包括磁铁、机械安装、信号链、算法和诊断。
- AMR 天然输出 360°唯一角度：错误。典型双电桥 AMR 原生唯一范围是 180°。
- 磁铁越近越强越好：不严谨。磁场要满足器件窗口，但太近可能导致局部场不均、偏心误差放大或机械风险。
- ADC 分辨率高就等于角度精度高：错误。偏心、气隙、offset、相位和标定误差可能先限制绝对精度。
- AMR 一定不如 GMR (Giant Magnetoresistance，巨磁阻) 或 TMR (Tunnel Magnetoresistance，隧穿磁阻)：错误。不同路线要比较具体器件、磁路、接口、成本、温度和诊断要求。

## 我自己的判断

AMR 最值得学的不是“某个芯片怎么用”，而是它非常清楚地暴露了磁编码器的系统本质：传感器只把磁场变成信号，角度唯一性、机械误差、采样误差和控制可用性都要靠系统设计闭合。对工程师来说，AMR 是理解“原理限制如何变成选型条件”的好案例。

## 仍不确定的问题

- 当前机器人电机项目如果选 AMR，是更需要转子端 FOC 角度，还是输出端关节角？
- 目标电机极对数、最高转速、控制周期和接口条件还没固定，无法判断 180° AMR 是否可直接用。
- 具体候选芯片需要结合供应链、封装、磁铁尺寸和 EMC 约束再做二次选型。

## 可复习卡片候选

- Q: 为什么常见 AMR 角度传感器存在 180°歧义？
  A: AMR 电阻对磁化轴方向敏感，但常不能区分方向相反的 N/S 极性，因此信号常呈 `sin(2theta)`、`cos(2theta)`。
  Source: 用户追问 2026-06-22
- Q: 两组 AMR 电桥为什么通常相差 45°，却能得到相差 90°的 sin/cos 信号？
  A: AMR 是双角度效应，输出随 `2theta` 变化，所以物理 45° 的电桥旋转会变成 90° 的电信号相位差。
  Source: 用户追问 2026-06-25
- Q: AMR 方案什么时候可以用于 BLDC 转子角？
  A: 如果 180° 机械歧义在电角度上等效，例如偶数极对 BLDC 的换相/FOC 场景，AMR 180° 角度可能可用；若要机械 360° 唯一位置，需要额外象限或基准。
  Source: AMR 学习笔记 2026-06-25
- Q: AMR 调试时 `Vrad` 半径异常优先说明什么？
  A: 优先怀疑磁场不足、气隙变化、偏心、磁铁退磁、欠饱和或模拟信号链异常；它是比最终角度更早暴露问题的诊断量。
  Source: AMR 学习笔记 2026-06-25
- Q: 为什么高速时 AMR 角度误差可能变大？
  A: 如果 `Vsin` 和 `Vcos` 不是同步采样，采样时间差会在高速旋转时变成相位误差，直接映射成角度误差。
  Source: Analog Devices AN-1314
- Q: AMR 公式里的 `cos²θ` 为什么不是人为平方？
  A: 第一个 `cosθ` 来自把电流投影到磁化方向 `M`，第二个 `cosθ` 来自把沿 `M` 产生的电场投影回电流/测量方向 `I`，所以沿电流方向看到的是 `cos²θ`。
  Source: 用户追问 2026-06-25
- Q: 为什么 AMR 推导时不能只投影一次？
  A: 因为材料按 `M` / 垂直 `M` 两个方向表现出不同电阻率，但电压表测的是原电流方向 `I` 的压降；只投影一次只得到材料方向上的分量，还没回到实际测量方向。
  Source: 用户追问 2026-06-25

## 已审核闪卡

> 只把人工审核通过、准备导出到 Mochi 的卡片放到这里。导出脚本只读取这个区域，不读取候选区。

## 来源

- [Analog Devices: AN-1314 AMR Angle Sensors](https://www.analog.com/en/resources/app-notes/an-1314.html)
- [Texas Instruments: TMAG6180-Q1 Automotive High-Precision Analog AMR 360° Angle Sensor datasheet](https://www.ti.com/lit/gpn/tmag6180-q1)
- [Sensitec: AMR sensors](https://www.sensitec.com/en/products-and-solutions/sensorchips/amr-sensors/)
- [Sensitec: AA745Cxx-LB MagnetoResistive Angle Sensor datasheet](https://www.sensitec.com/wp-content/uploads/2024/12/SENSITEC_AA745Cxx-LB_DSE_04.pdf)
- [Sensitec: AA747 MagnetoResistive Angle Sensor datasheet](https://www.sensitec.com/wp-content/uploads/2023/07/AA747_DSE_09.pdf)
- [NXP: KMZ60 Angle Sensor with Integrated Amplifier](https://www.nxp.com/products/KMZ60)
- [Honeywell: HMC1501/HMC1512 Magnetic Displacement Sensors datasheet](https://www.honeywell.com.cn/content/dam/aerobt/en/documents/learn/products/sensors/datasheet/N61-2042-000-000_MDS_HMC15011512-ds.pdf)
- [Yang and Li: Progress on Anisotropic Magnetoresistance Effect in Perovskite Manganites](https://memdlen.nimte.ac.cn/uploadfiles/site17/pdf/2013-8.pdf)
- [[Projects/电机学/02_Distilled_Notes/02_器件专题/磁编码器学习系统/地图 - 磁编码器学习]]
