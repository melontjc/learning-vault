# 笔记 - TMR 磁感知原理

```yaml
project: 电机学
subsystem: 磁编码器学习系统
topic: TMR 磁感知原理
type: principle
status: distilled
created_at: 2026-06-23
review_required: true
review_tool: anki
```

## 阅读导航

- [[#一句话结论|一句话结论]]
- [[#缩写与符号声明|缩写与符号]]
- [[#工作原理|工作原理]]
- [[#角度检测方式|角度检测方式]]
- [[#实际应用方案|实际应用方案]]
- [[#选型与测试|选型与测试]]
- [[#行业调研|行业调研]]
- [[#可复习卡片候选|卡片候选]]

## 一句话结论

TMR (Tunnel Magnetoresistance，隧穿磁阻) 通过磁隧道结中两磁层相对方向改变电子隧穿概率；它通常具有高灵敏度和较大输出，但编码器精度仍由磁场窗口、磁路、安装、信号链和标定共同决定。

## 缩写与符号声明

| 缩写/符号 | 英文全称或英文来源 | 中文名称/含义 | 本文中的作用 |
|---|---|---|---|
| TMR | Tunnel Magnetoresistance | 隧穿磁阻 | 本文的磁感知原理 |
| MTJ | Magnetic Tunnel Junction | 磁隧道结 | TMR 基本敏感单元 |
| ADC | Analog-to-Digital Converter | 模数转换器 | 数字化桥式输出 |
| `X/Y` | orthogonal bridge outputs | 正交电桥输出 | 经 `atan2` 计算角度 |

## 工作原理

MTJ 由自由磁层、纳米级绝缘隧穿层和固定磁层组成：

```text
自由层与固定层接近平行 -> 隧穿概率较高 -> 电阻较低
自由层与固定层接近反平行 -> 隧穿概率较低 -> 电阻较高
```

外部磁场旋转时，自由层方向随之变化，固定层保持参考方向，二者夹角变化转化为电阻变化。

![TDK TMR 角度传感原理](https://product.tdk.com/system/files/pov_tmr-angle-sensors_tmr00004_en.png)

这张图让我看什么：TMR 不是直接输出角度；它先把磁场方向变成 MTJ 电阻，再通过电桥和算法得到角度。

## 角度检测方式

八个或更多 TMR 元件可以组成 X/Y 两组正交惠斯通电桥，产生相差 90°的 sin/cos 差分信号，再用四象限 `atan2(Y, X)` 得到 0–360°角度。

角度传感器通常要求外部磁场位于指定工作范围。Allegro AN119 给出的典型示例范围为 25–90 mT，但这不是所有 TMR 芯片的通用规格，必须查目标 datasheet。

## 实际应用方案

1. 单对极轴端磁铁 + TMR 正交桥 + 外部 ADC/MCU，用于高带宽模拟角度链路。
2. 集成 TMR 角度 IC 直接输出数字角度，用于转子位置和工业编码器。
3. TMR 双通道或冗余角度方案，用于需要诊断和安全覆盖的位置检测。

## 选型与测试

关注角度误差、磁场工作窗口、桥阻和功耗、输出幅值、噪声、带宽、温漂、磁滞、接口与诊断。测试时必须扫描磁场强度、角度、气隙、偏心、温度和转速，而不是只在室温中心气隙测一次。

## 行业调研

- 调研日期：2026-06-23。
- Allegro AN119 将 TMR/xMR 角度方案用于 BLDC 转子位置、转向角、轮速和曲轴位置等场景。
- TDK 提供 TMR 角度传感产品和原理资料，说明 TMR 已进入量产角度应用。
- “TMR 灵敏度高”不等于“所有 TMR 编码器精度最高”，也不能据此推断市场份额。

## 常见误区

- TMR 就是磁环：错误，TMR 是传感原理，磁环是产生被测磁场的旋转目标。
- 磁场越强越好：错误，应落在芯片规定的工作窗口。
- TMR 一定比 GMR/AMR 准：错误，系统误差可能由机械和磁路先决定。

## 可复习卡片候选

- Q: TMR 元件为什么能感知磁场方向？
  A: 外部磁场改变自由层方向，使它与固定层夹角变化，进而改变磁隧道结的电子隧穿概率和电阻。
  Source: 用户追问 2026-06-22
- Q: TMR 角度传感器为什么需要两组正交电桥？
  A: 两组桥产生 sin/cos 类信号，使用 `atan2` 才能判断完整象限并得到 0–360°角度。
  Source: 磁编码器学习系统

## 来源

- [Allegro: TMR for 2D Angle Sensing, AN119](https://www.allegromicro.com/-/media/files/application-notes/an119-tmr-for-2d-angle-sensing.pdf)
- [TDK: TMR Sensors Product Overview](https://product.tdk.com/en/techlibrary/productoverview/tmr-angle-sensors.html)
- [[Projects/电机学/02_Distilled_Notes/02_器件专题/磁编码器学习系统/地图 - 磁编码器学习]]
