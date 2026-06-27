# 补充 - DCDC 电源测试核心参数

```yaml
project: 电机学
topic: DCDC 电源测试
type: supplement
map_linked: false
learning_goal: 看懂机器人电机模组驱动硬件，具备基础故障排查能力
status: supplement
created_at: 2026-06-17
review_required: false
review_tool: anki
```

## 阅读导航

- 先看结论
  - [[#为什么单独补充|为什么单独补充]]
  - [[#一句话结论|一句话结论]]
  - [[#最小测试矩阵|最小测试矩阵]]
- 五个核心测试
  - [[#Top 1：输出电压准确度与线性/负载调整率|Top 1：输出电压准确度与调整率]]
  - [[#Top 2：输出纹波与开关噪声|Top 2：输出纹波与开关噪声]]
  - [[#Top 3：负载瞬态响应|Top 3：负载瞬态响应]]
  - [[#Top 4：效率与温升|Top 4：效率与温升]]
  - [[#Top 5：SW 节点/开关波形异常|Top 5：SW 节点波形异常]]
- 看图/工程应用
  - [[#图例：纹波到底长什么样|纹波图例]]
  - [[#图例：SW 波形正常/异常对比|SW 波形对比图例]]
  - [[#用户追问整理：振铃本质、工程目标和额定值|SW 振铃追问整理]]
  - [[#测试记录表模板|测试记录表模板]]
  - [[#最小判断流程|最小判断流程]]
- 复习与来源
  - [[#未进入 Top5 但要留意|未进入 Top5 但要留意]]
  - [[#可复习卡片候选|可复习卡片候选]]
  - [[#已审核闪卡|已审核闪卡]]
  - [[#来源|来源]]

## 为什么单独补充

这篇不进入主学习地图。它服务一个具体工作场景：你在做电机驱动板电源测试时，需要用尽量少的测试项判断 DCDC/供电芯片是否稳定，以及设计或 layout 是否有致命问题。

默认测试对象：

```text
电机驱动板上的低压 Buck/DCDC rail
例如：12 V -> 5 V、5 V -> 3.3 V、驱动芯片辅助供电、MCU/传感器供电
```

这篇不覆盖三相功率级 VBUS 大功率测试，也不替代完整 EMI、环路稳定性或可靠性验证。

## 一句话结论

DCDC 板级电源测试最小核心不是把所有 datasheet 参数都测一遍，而是先抓住 5 件事：输出准不准、纹波噪声大不大、负载突变能不能稳住、效率温升是否异常、SW 节点波形有没有 layout 致命问题。

具体 pass/fail 阈值以该电源 rail 的设计规格和芯片 datasheet 为准。没有 rail 级规格时，先不要凭感觉判定“合格”，要回到负载芯片允许电压范围、DCDC datasheet、参考设计和系统裕量。

## 最小测试矩阵

不要一上来铺太多 case。先用 3 × 3 × 3 的思路建立最小覆盖。

### 输入电压

| 条件 | 含义 |
|---|---|
| `Vin_min` | 系统允许的最低输入，例如电池低电、前级 rail 下限 |
| `Vin_nom` | 标称输入，例如 12 V、24 V、48 V 或前级典型值 |
| `Vin_max` | 系统允许的最高输入，例如满电、适配器上限、前级容差上限 |

### 输出负载

| 条件 | 含义 |
|---|---|
| `Iout_no_load` | 空载或最小负载，观察是否跳脉冲、过冲或轻载噪声异常 |
| `Iout_typ` | 典型工作电流，代表正常运行状态 |
| `Iout_max` | 设计最大连续负载，不等同于短路或极限破坏测试 |

### 测试状态

| 状态 | 目的 |
|---|---|
| 稳态 | 看输出准确度、纹波、效率、SW 波形 |
| 负载阶跃 | 看瞬态过冲/下冲和恢复时间 |
| 热稳定后 | 看温升、热漂移、是否触发降额或保护 |

## Top 1：输出电压准确度与线性/负载调整率

### 测什么

测输出电压是否在允许范围内，以及输入电压、负载变化时输出电压漂多少。

```text
输出准确度：Vout_measured 是否接近 Vout_target
线性调整率：Vin 变化时 Vout 变化多少
负载调整率：Iout 变化时 Vout 变化多少
```

### 为什么重要

这是最基础的“电源有没有稳住”。如果输出 DC 值都不对，后面的纹波、瞬态、热测试意义会下降。

对电机驱动板来说，错误的低压供电可能导致：

- MCU 欠压复位或异常运行。
- 编码器/TMR 角度跳变。
- 栅极驱动芯片 UVLO。
- ADC 参考或采样放大器偏移。
- 通信、传感器、保护逻辑误动作。

### 怎么测

仪器：

- 万用表测 DC 电压。
- 电子负载设置 `Iout_no_load / Iout_typ / Iout_max`。
- 可调输入电源或系统输入源提供 `Vin_min / Vin_nom / Vin_max`。

步骤：

1. 在 DCDC 输出电容附近测 `Vout`，不要只在远端连接器测。
2. 对每个 `Vin`，分别切换三个负载点。
3. 记录 `Vout_min / Vout_nom / Vout_max`。
4. 如果 rail 还供给远端负载，再补测负载端电压，判断走线压降。

### 记录什么

| 项目 | 记录值 |
|---|---|
| `Vin` | 实测输入电压 |
| `Iout` | 实测或电子负载设定电流 |
| `Vout_cap` | 输出电容附近电压 |
| `Vout_load` | 负载端电压，可选 |
| `delta_Vout` | 相对目标值偏差 |

### 异常通常指向什么

| 异常               | 可能原因                                |
| ---------------- | ----------------------------------- |
| Vout 全部偏高/偏低     | 反馈电阻错误、FB 参考理解错、焊接/料号错误             |
| 负载越大 Vout 越低     | 输出走线压降、限流、功率路径阻抗过大、补偿或电感选型问题        |
| Vin 变化时 Vout 明显漂 | line regulation 差、前级输入不稳、布局噪声耦合到 FB |
| 空载 Vout 异常高      | 轻载模式、最小负载需求、反馈路径异常                  |

## Top 2：输出纹波与开关噪声

### 测什么

测输出端的 AC 分量，包括：

```text
低频/开关频率相关纹波
高频 switching spike
噪声尖峰和振铃
```

### 为什么重要

输出纹波和开关噪声会直接污染 MCU、传感器、采样放大器、编码器和通信接口。电机驱动板本来就是强噪声环境，如果 DCDC 自己又把噪声打进低压 rail，会让很多问题表现成“偶发、玄学、难复现”。

它还能暴露 layout 问题：

- 输入/输出电容离芯片太远。
- 热回路面积过大。
- SW 节点太大或靠近敏感线。
- FB 走线被 SW 或电感耦合。
- 地回流路径不合理。

### 图例：纹波到底长什么样

![ADI 输出纹波与开关瞬态波形](https://www.analog.com/en/_/media/images/analog-dialogue/en/volume-48/number-3/articles/understanding-switching-reg-output-artifacts/understanding-switching-reg-output-artifacts-fig01.png)

图源：[Analog Devices: Understanding Switching Regulator Output Artifacts](https://www.analog.com/en/resources/analog-dialogue/articles/understanding-switching-reg-output-artifacts.html)

这张图要看两层信息：

1. 比较平缓的周期性起伏，就是跟开关频率相关的输出纹波。
2. 叠在边沿附近的尖峰和振铃，就是 switching transient / 高频噪声。

所以测试记录里最好分开写：

```text
Vout_ripple_pp_20MHz：限带后看低频纹波
Vout_spike_pp_full_bw：全带宽下看高频尖峰
```

![MPS 输出纹波 LF ripple 与 HF noise](https://media.monolithicpower.com/wysiwyg/1_3.png)

图源：[MPS: Output Voltage Ripple Measurement and Reduction](https://www.monolithicpower.com/learning/resources/output-voltage-ripple-measurement-and-reduction-for-dc-dc-voltage-regulators)

这张图适合建立直觉：

- `LF Ripple` 更像周期性波浪，主要由电感电流纹波、输出电容、ESR/ESL 共同决定。
- `HF Noise` 更像窄尖峰，常和 SW 节点的高 `dV/dt`、寄生电容、电感/电容 ESL、测量环路有关。

### 怎么测

仪器：

- 示波器。
- 短地弹簧或同轴测量夹具。
- 电子负载。

步骤：

1. 示波器探头接在输出电容两端，优先用短地弹簧。
2. 避免使用长鳄鱼夹地线，否则会人为放大尖峰。
3. 分别在 `Iout_no_load / Iout_typ / Iout_max` 下测量。
4. 建议分两种口径记录：`20 MHz bandwidth limit` 下的纹波，以及全带宽下的尖峰。
5. 同时看频谱直觉：主纹波是否跟开关频率相关，尖峰是否出现在 SW 翻转瞬间。

### 记录什么

| 项目                      | 记录值              |
| ----------------------- | ---------------- |
| `Vout_ripple_pp_20MHz`  | 20 MHz 限带下峰峰值    |
| `Vout_spike_pp_full_bw` | 全带宽下尖峰峰峰值        |
| `load_condition`        | 当前负载             |
| `probe_method`          | 短地弹簧/同轴/普通探头     |
| `noise_pattern`         | 周期纹波、随机毛刺、负载相关噪声 |

### 异常通常指向什么

| 异常 | 可能原因 |
|---|---|
| 纹波明显超规格 | 输出电容不足、ESR/ESL 不合适、电感纹波电流过大 |
| 尖峰特别高 | 热回路过大、输入电容布局差、SW 振铃严重 |
| 轻载噪声异常 | PFM/跳脉冲模式、最小负载不足、控制模式特性 |
| FB 附近噪声跟 SW 同步 | FB 走线靠近 SW、电感或大电流回路 |

## Top 3：负载瞬态响应

### 测什么

测负载快速变化时，输出电压的过冲、下冲和恢复时间。

```text
Iout_step_low -> Iout_step_high
观察 Vout undershoot 和 recovery

Iout_step_high -> Iout_step_low
观察 Vout overshoot 和 recovery
```

### 为什么重要

电机驱动板上的低压 rail 负载不是恒定的。MCU、通信、传感器、栅极驱动、指示灯、外设都可能带来动态电流。如果瞬态响应差，稳态看起来合格，实际运行时仍可能复位、通信异常或传感器跳变。

瞬态响应还能暴露：

- 输出电容不足。
- 环路补偿不合适。
- 电感饱和或选型偏小。
- layout 让反馈信号滞后或被噪声污染。

### 怎么测

仪器：

- 电子负载的 dynamic mode。
- 示波器同步观察 `Vout`。
- 短地弹簧测输出电容两端。

步骤：

1. 选择一个实际有意义的阶跃，例如 `Iout_typ <-> Iout_max`。
2. 如果不知道实际负载阶跃，先用 `25% -> 75% max load` 做探索。
3. 设置合理 slew rate，不要一开始用极限最快边沿。
4. 观察负载上升沿的 `Vout_undershoot`。
5. 观察负载下降沿的 `Vout_overshoot`。
6. 记录恢复到规格范围内所需时间。

### 记录什么

| 项目 | 记录值 |
|---|---|
| `I_step` | 负载阶跃范围 |
| `slew_rate` | 电子负载电流变化速度 |
| `Vout_undershoot` | 负载加重时最低点 |
| `Vout_overshoot` | 负载减轻时最高点 |
| `recovery_time` | 回到允许范围所需时间 |
| `ringing` | 是否有明显振铃、频率和衰减 |

### 异常通常指向什么

| 异常 | 可能原因 |
|---|---|
| 下冲太大 | 输出电容不足、环路响应慢、电感限流或饱和 |
| 过冲太大 | 环路补偿不合适、输出电容/ESR 搭配不当 |
| 振铃久不衰减 | 环路相位裕量不足、输出网络或 layout 寄生参数异常 |
| 大负载阶跃后掉电重启 | 进入限流、UVLO、输入源能力不足、输入电容不足 |

## Top 4：效率与温升

### 测什么

测 DCDC 在典型和最大负载下的效率，以及芯片、电感、二极管/同步 MOS、输入/输出电容的温升。

```text
效率 = Pout / Pin = (Vout × Iout) / (Vin × Iin)
温升 = 热稳定后的器件温度 - 环境温度
```

### 为什么重要

效率和温升是判断电源是否“能长期工作”的入口。很多 DCDC 问题不是上电立刻坏，而是在满负载、外壳封闭、环境温度升高后慢慢进入热失控、降额或保护。

对 layout 的意义：

- 功率回路铜皮太细会增加损耗。
- 散热铜皮/过孔不足会让芯片温升高。
- 电感饱和或 DCR 大会明显发热。
- 输入电容纹波电流过大也会发热。

### 怎么测

仪器：

- 万用表或电源/电子负载读数。
- 热像仪或测温枪。
- 电子负载。

步骤：

1. 在 `Vin_nom` 下测 `Iout_typ` 和 `Iout_max`。
2. 记录 `Vin / Iin / Vout / Iout`。
3. 让板子运行到热稳定，至少观察温度趋于平稳。
4. 记录 DCDC 芯片、电感、二极管/同步 MOS、输入输出电容温度。
5. 如果条件允许，再在 `Vin_min` 和 `Vin_max` 下各测一次最大负载温升。

### 记录什么

| 项目 | 记录值 |
|---|---|
| `Pin` | 输入功率 |
| `Pout` | 输出功率 |
| `efficiency` | 效率 |
| `T_ic` | DCDC 芯片温度 |
| `T_inductor` | 电感温度 |
| `T_cap_in/out` | 输入/输出电容温度 |
| `ambient` | 环境温度 |
| `thermal_time` | 运行多久后记录 |

### 异常通常指向什么

| 异常 | 可能原因 |
|---|---|
| 效率明显低 | 电感 DCR 大、二极管损耗高、开关频率过高、器件选型不合适 |
| 芯片局部过热 | 散热铜皮不足、过孔不足、输入输出回路布局差 |
| 电感很热 | 电感饱和、DCR 大、纹波电流过大 |
| 电容发热 | 纹波电流过大、电容类型或耐压不合适 |
| 温度升高后 Vout 漂或关断 | 热保护、限流、器件热降额或反馈热漂移 |

## Top 5：SW 节点/开关波形异常

### 测什么

测 DCDC 的 SW 节点波形是否有过冲、振铃、异常占空比、频率漂移或不正常跳变。

SW 节点是最吵、最危险、最能暴露 layout 问题的节点之一。

### 为什么重要

输出电压可能暂时看起来正常，但 SW 节点如果过冲过高、振铃严重或波形异常，长期可能导致：

- DCDC 芯片损坏。
- EMI 严重。
- 低压 rail 被开关噪声污染。
- 邻近编码器、ADC、通信线被耦合干扰。
- 芯片进入异常工作模式。

### 图例：SW 波形正常/异常对比

先记住：SW 节点本来就不是平滑直流，而是一个高速开关方波。判断重点不是“有没有一点尖峰”，而是：

- 过冲/下冲有没有接近或超过芯片 SW 绝对最大额定值。
- 振铃是不是很快衰减。
- 振铃有没有同步污染到 `Vout`、`FB`、ADC、编码器或通信线。

#### 1. 理想化正常形态

```text
Vsw
Vin  ┌────────┐      ┌────────┐
     │        │      │        │
0 V ─┘        └──────┘        └────
        Ton      Toff    Ton
```

理想上，Buck 的 SW 波形主要在 `0 V` 和 `Vin` 之间切换。真实板子上边沿附近通常会有少量尖峰和振铃，但应幅度可控、很快衰减，并且不越过器件规格。

#### 2. 可接受/已改善：有少量过冲，但振铃很快被压住

![ADI SW 节点振铃已被抑制的波形](https://www.analog.com/en/_/media/analog/en/landing-pages/technical-articles/the-unseen-ring/816454-fig-10.jpg?la=en&rev=51fe818852a44e3999ef04eb0d9ff633)

图源：[Analog Devices: The Unseen Ring: Taming Parasitics in Buck Converters Using a Snubber](https://www.analog.com/en/resources/technical-articles/the-unseen-ring.html)

这类波形可以作为“较健康”的直觉参考：

1. 主体仍然是清楚的开关方波。
2. 上升沿/下降沿附近有过冲或下冲，但振铃只持续很短时间。
3. 是否合格不能只看图片，要回到 `Vsw_max / Vsw_min`、芯片绝对最大额定值、EMI 和系统噪声裕量。

#### 3. 有问题：过冲高，后面拖着一串明显振铃

![ADI SW 节点过冲与严重振铃波形](https://www.analog.com/en/_/media/analog/en/landing-pages/technical-articles/the-unseen-ring/816454-fig-05.jpg?la=en&rev=f59646ed49e141ef85c53040d0397a5d)

图源：[Analog Devices: The Unseen Ring: Taming Parasitics in Buck Converters Using a Snubber](https://www.analog.com/en/resources/technical-articles/the-unseen-ring.html)

这类波形重点看三件事：

1. 上升沿后冲到高于 `Vin` 的尖峰，就是 `Vsw_max` 过冲。
2. 尖峰后面一串逐渐衰减的高频摆动，就是 SW 振铃。
3. 如果幅度大、持续久，通常要怀疑寄生电感/电容、热回路面积、输入电容位置、SW 铜皮面积、走线长度或 RC snubber/栅极电阻设置。

#### 4. 先排除测量假振铃

![ADI SW 节点不同探头接地方式下的测量对比](https://www.analog.com/en/_/media/images/analog-dialogue/en/volume-58/number-4/articles/lab-skills-for-switch-mode-power-supply-eval-part-1/710645-fig-09.svg?la=en&rev=b7b3577066b84934908b9294a7401779&sc_lang=en)

图源：[Analog Devices: Lab Skills for Switch-Mode Power Supply Evaluation - Part 1](https://www.analog.com/en/resources/analog-dialogue/articles/lab-skills-for-switch-mode-power-supply-eval-part-1.html)

如果用普通长地线测 SW，很容易把探头地线环路的寄生电感也测进去，看到比真实情况更夸张的尖峰和振铃。判断 layout 前，先用短地弹簧、短 pigtail 或合适差分探头复测。

| 对比项 | 正常/可接受 | 有问题的振铃 |
|---|---|---|
| 主体波形 | `0 V` 和 `Vin` 之间切换清楚 | 主体仍切换，但边沿被大尖峰和振铃淹没 |
| 过冲/下冲 | 有限，留有规格裕量 | 接近或超过 SW 绝对最大额定值 |
| 衰减 | 1 到数个周期内明显衰减 | 持续很多周期，拖尾长 |
| 影响 | 不明显污染 `Vout/FB` | 常同步污染输出、反馈或邻近敏感线 |
| 常见原因 | 正常寄生参数，不一定需要整改 | 热回路大、输入电容远、SW 节点大、走线长、吸收不足 |

### 用户追问整理：振铃本质、工程目标和额定值

这部分来自实际追问，优先做成闪卡。

#### 1. SW 振铃为什么会产生

SW 振铃本质上是寄生电感和寄生电容被高速开关边沿激发后的 LC 振荡。

DCDC 的 SW 节点在 MOSFET 导通/关断瞬间有很高的 `dV/dt` 和 `dI/dt`。实际 PCB、封装和器件都不是理想元件，会自然带有寄生参数：

- 寄生电感：布线、过孔、封装引脚、MOSFET 回路、输入电容到芯片之间的热回路。
- 寄生电容：MOSFET `Coss/Cds`、二极管结电容、SW 铜皮对地/对内层的寄生电容、探头输入电容。

这些寄生 `L` 和 `C` 形成谐振网络。每次 SW 快速翻转，就像敲了一下这个网络，于是边沿后面出现过冲、下冲和逐渐衰减的高频振铃。

```text
快速开关边沿
  -> 激发寄生 L/C
  -> LC 储能来回交换
  -> SW 过冲、下冲、振铃
  -> 被等效电阻和损耗逐渐耗散
```

振铃频率可用下面的直觉公式估算：

```text
f_ring ≈ 1 / (2π√(L_parasitic × C_parasitic))
```

所以，布线、过孔、输入电容位置、MOSFET/芯片封装、SW 铜皮面积都会影响 SW 振铃。

#### 2. 测试环境也可能制造假振铃

示波器探头不是透明的。普通长地线会形成额外电感，探头输入会带来额外电容。长地线环路还容易像天线一样接收高频噪声。

因此示波器上看到的 SW 振铃可能有三种情况：

- 板子真实存在的 SW 振铃。
- 探头和长地线引入的测量假振铃。
- 真实振铃被错误测量方法进一步放大。

排查时不要只测一次就下结论。应该用短地弹簧、短 pigtail 或合适差分探头复测，再判断是不是 layout 或器件问题。

#### 3. 最好的 SW 波形也不等于完全没有振铃

实际最好的 SW 波形，通常也会在开关瞬间有少量过冲、下冲或振铃。因为只要有高速开关，就一定存在寄生电感、寄生电容和有限的边沿速度。

硬件工程师的目标不是把振铃绝对消灭，而是把它控制在可接受范围内：

- `Vsw_max / Vsw_min` 不碰到器件极限，并留有可靠性裕量。
- 振铃能快速衰减，不拖很多周期。
- 不明显污染 `Vout`、`FB`、ADC、编码器、通信线。
- EMI、效率、温升和长期可靠性仍然可接受。

工程判断应该从“有没有振铃”变成“振铃多大、多久、是否超规格、是否影响系统”。

如果为了压振铃把开关边沿做得太慢，也会带来代价：开关损耗上升、效率下降、芯片或 MOSFET 更热。所以 SW 波形优化本质上是噪声、损耗、温升和可靠性的折中。

#### 4. 绝对最大额定值看哪里

这里的芯片绝对最大额定值，主要指 DCDC 芯片 datasheet 里 SW/LX/PH 等开关节点引脚的电压范围。

常见表项会出现在 `Absolute Maximum Ratings`，名称可能是：

```text
SW pin voltage
LX pin voltage
PH pin voltage
SW to GND
BOOT-SW voltage
SW transient voltage
```

测 SW 波形时，要把：

```text
Vsw_max：SW 最高过冲
Vsw_min：SW 最低下冲
```

拿去对照 datasheet 的 SW/LX/PH 引脚绝对最大额定值。

注意：绝对最大额定值不是正常工作目标，而是不能越过的边界。设计上不能长期贴着它跑，需要留裕量。很多 datasheet 还会给瞬态脚注，例如允许 SW 在很短时间内低于地或高于某个值，持续时间可能写成 `for < 10 ns` 或 `transient`，这些脚注也要一起看。

### 怎么测

仪器：

- 示波器。
- 合适耐压的探头，优先短地连接或差分探头。
- 电子负载。

安全提醒：

- 确认探头耐压和地连接方式，避免把高电位节点通过示波器地短到系统地之外的位置。
- 不要在高功率 VBUS 测试里随意探 SW 节点；本篇默认低压 DCDC rail。

步骤：

1. 在 `Vin_nom / Iout_typ` 下先看 SW 基本形态。
2. 再看 `Vin_max / Iout_max`，通常这是过冲和热压力较大的组合。
3. 观察上升沿、下降沿是否有明显振铃。
4. 记录最高过冲电压、最低下冲电压、振铃频率和衰减。
5. 对照芯片 SW 绝对最大额定值和 layout guideline。

### 记录什么

| 项目 | 记录值 |
|---|---|
| `Vsw_max` | SW 最高过冲 |
| `Vsw_min` | SW 最低下冲 |
| `ringing_freq` | 振铃频率 |
| `ringing_decay` | 振铃衰减情况 |
| `fsw` | 实测开关频率 |
| `duty_pattern` | 占空比是否稳定、是否跳脉冲 |

### 异常通常指向什么

| 异常 | 可能原因 |
|---|---|
| SW 过冲接近或超过额定 | 热回路面积大、输入电容远、寄生电感大 |
| 振铃严重 | SW 节点布局差、走线太长、缓冲/吸收不足 |
| 频率异常跳变 | 轻载模式、限流、补偿问题、输入输出不稳定 |
| SW 噪声耦合到 Vout/FB | SW 铜皮过大、FB 走线靠太近、地分割或回流错误 |

## 测试记录表模板

复制这张表，每个 rail 一张。

| Rail | 芯片 | Vin 条件 | Iout 条件 | Vout 实测 | 纹波/噪声 | 瞬态下冲/过冲 | 效率 | 热点温度 | SW 过冲/振铃 | 结论 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5V |  | Vin_min | no_load |  |  |  |  |  |  |  |
| 5V |  | Vin_nom | typ |  |  |  |  |  |  |  |
| 5V |  | Vin_max | max |  |  |  |  |  |  |  |

更细一点可以加：

| 补充项          | 记录                          |
| ------------ | --------------------------- |
| 探头方式         | 短地弹簧 / 同轴 / 普通探头            |
| 示波器带宽设置      | 20 MHz / full bandwidth     |
| 环境温度         |                             |
| 热稳定时间        |                             |
| pass/fail 依据 | datasheet / 设计规格 / 负载芯片允许范围 |
| 异常截图编号       |                             |

## 未进入 Top5 但要留意

这些不是当前最小工作量清单，但如果 Top5 有异常，或产品阶段更靠近量产，就应该补上。

| 项目 | 什么时候补测 |
|---|---|
| 启动波形 | 上电顺序敏感、MCU 复位异常、传感器初始化失败 |
| EN/PG 时序 | 多 rail 上电顺序、驱动芯片 enable、MCU reset 相关 |
| UVLO/OCP/OTP | 要确认保护阈值、短路保护、过温关断是否可恢复 |
| EMI 近场 | SW 振铃大、通信异常、编码器跳变、整改噪声问题 |
| 环路 Bode | 瞬态振铃久、输出电容改型、补偿网络不确定 |

## 最小判断流程

```text
先确认 DC 输出准确
  -> 再测纹波和尖峰
  -> 再测负载瞬态
  -> 再看效率温升
  -> 最后用 SW 节点定位 layout/开关问题
```

如果只能做一天测试，优先顺序就是上面这条链路。它不能证明设计完美，但能快速排除最容易造成驱动板不稳定的电源硬伤。

## 可复习卡片候选

- Q: DCDC 板级测试最小核心 5 项是什么？
  A: 输出电压准确度与调整率、输出纹波与开关噪声、负载瞬态响应、效率与温升、SW 节点/开关波形异常。
- Q: 为什么输出纹波测试不能用普通长地线随便测？
  A: 长地线会形成寄生电感环路，容易人为放大开关尖峰，导致误判。
- Q: 负载瞬态响应主要看哪三个值？
  A: 负载加重时的下冲、负载减轻时的过冲、恢复到允许范围所需时间。
- Q: 效率和温升为什么能暴露 layout 问题？
  A: 功率回路阻抗、散热铜皮、过孔、电感和电容选型都会影响损耗和局部温升。
- Q: SW 节点为什么能暴露 DCDC layout 致命问题？
  A: SW 是高速高 dV/dt 节点，过冲、振铃和噪声耦合常由热回路、输入电容位置、SW 铜皮和 FB 走线问题引起。
- Q: DCDC pass/fail 阈值应该从哪里来？
  A: 从该 rail 的设计规格、负载芯片允许电压范围、DCDC datasheet 和系统裕量来定，而不是凭感觉。

## 已审核闪卡

- Q: SW 振铃的本质是什么？
  A: SW 振铃本质上是寄生电感和寄生电容被高速开关边沿激发后的 LC 振荡，表现为过冲、下冲和逐渐衰减的高频摆动。
  Tags: dcdc sw ringing lc user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: DCDC 中哪些寄生参数容易形成 SW 振铃？
  A: 常见寄生电感来自布线、过孔、封装和热回路；常见寄生电容来自 MOSFET `Coss/Cds`、二极管结电容、SW 铜皮对地电容和探头输入电容。
  Tags: dcdc sw parasitic_layout user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 为什么 SW 每次快速翻转都会激发振铃？
  A: 快速开关边沿相当于给寄生 LC 网络注入能量，电感和电容之间来回交换能量，于是出现过冲、下冲和振铃，随后被等效电阻和损耗耗散。
  Tags: dcdc sw ringing cause user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: SW 振铃频率和寄生 L/C 的关系是什么？
  A: 振铃频率可用 `f_ring ≈ 1 / (2π√(L_parasitic × C_parasitic))` 建立直觉；寄生 L 或 C 越大，谐振频率通常越低。
  Tags: dcdc sw ringing formula user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 为什么示波器长地线可能制造“假振铃”？
  A: 长地线会引入额外寄生电感，和探头输入电容、被测节点高频噪声形成额外环路，可能放大尖峰或制造测量假象。
  Tags: dcdc oscilloscope measurement_ringing user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 判断 SW 振铃前为什么要更换探头接地方式复测？
  A: 因为普通长地线测到的振铃可能包含测量假象；用短地弹簧、短 pigtail 或差分探头复测，才能更接近真实 SW 波形。
  Tags: dcdc oscilloscope measurement user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 最好的实际 SW 波形是否应该完全没有振铃？
  A: 不是。实际 SW 波形通常仍会有少量过冲、下冲或振铃；工程目标是让它幅度可控、快速衰减、不超规格、不影响系统。
  Tags: dcdc sw waveform user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 硬件工程师处理 SW 振铃的目标是什么？
  A: 不是绝对消灭振铃，而是控制 `Vsw_max/Vsw_min`、衰减时间、EMI、对 `Vout/FB` 和敏感信号的影响，让系统稳定可靠运行。
  Tags: dcdc sw ringing engineering_judgment user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: 为什么不能为了压 SW 振铃无限放慢开关边沿？
  A: 放慢边沿可以降低部分振铃和 EMI，但会增加开关损耗、降低效率并提高芯片或 MOSFET 温升，所以需要在噪声、效率、温升和可靠性之间折中。
  Tags: dcdc sw ringing tradeoff user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19
- Q: SW 波形中的绝对最大额定值主要看 datasheet 的哪个参数？
  A: 主要看 DCDC 芯片 datasheet 的 `Absolute Maximum Ratings` 中 SW/LX/PH 等开关节点引脚电压范围，并用实测 `Vsw_max/Vsw_min` 对照且留裕量。
  Tags: dcdc sw absolute_maximum_rating user_question
  Source: DCDC 电源测试核心参数 / 用户追问 2026-06-19

## 来源

- [TI: How the Switching Frequency Affects the Performance of Buck Converter](https://www.ti.com/lit/pdf/slvaed3)
- [Analog Devices AN-1144: Measuring Output Ripple and Switching Transients in Switching Regulators](https://www.analog.com/en/resources/app-notes/an-1144.html)
- [Analog Devices: Lab Skills for Switch-Mode Power Supply Evaluation - Part 1](https://www.analog.com/en/resources/analog-dialogue/articles/lab-skills-for-switch-mode-power-supply-eval-part-1.html)
- [Analog Devices: Understanding Switching Regulator Output Artifacts Expedites Power Supply Design](https://www.analog.com/en/resources/analog-dialogue/articles/understanding-switching-reg-output-artifacts.html)
- [Analog Devices: The Unseen Ring: Taming Parasitics in Buck Converters Using a Snubber](https://www.analog.com/en/resources/technical-articles/the-unseen-ring.html)
- [MPS: Output Voltage Ripple Measurement and Reduction for DC/DC Voltage Regulators](https://www.monolithicpower.com/learning/resources/output-voltage-ripple-measurement-and-reduction-for-dc-dc-voltage-regulators)
- [TI: Quick Reference Guide to TI Buck Switching DC/DC Application Notes](https://www.ti.com/lit/pdf/slva958)
