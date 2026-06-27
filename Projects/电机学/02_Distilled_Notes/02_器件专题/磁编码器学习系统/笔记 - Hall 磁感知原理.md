# 笔记 - Hall 磁感知原理

```yaml
project: 电机学
subsystem: 磁编码器学习系统
topic: Hall 磁感知原理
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

Hall effect（霍尔效应）把磁场分量转换成电压；三颗离散 Hall 常用于粗换相，而集成式二维/三维 Hall 角度芯片可以输出连续绝对角度，两者不能混为同一种精度等级。

## 缩写与符号声明

| 缩写/符号 | 英文全称或英文来源 | 中文名称/含义 | 本文中的作用 |
|---|---|---|---|
| IC | Integrated Circuit | 集成电路 | 集成 Hall 单元、ADC 和角度算法 |
| ADC | Analog-to-Digital Converter | 模数转换器 | 数字化 Hall 电压 |
| FOC | Field-Oriented Control | 磁场定向控制 | 使用连续转子角度 |
| `Bx/By/Bz` | magnetic flux density components | 三轴磁感应强度分量 | 计算磁场方向 |

## 工作原理

载流材料处在垂直磁场中时，载流子受洛伦兹力偏转，在材料横向形成 Hall 电压。简化理解：

```text
磁场分量变化 -> Hall 电压变化 -> 放大/ADC -> 磁场或角度
```

单个 Hall 单元主要测一个方向的磁场分量。角度芯片会组合多个方向的 Hall 单元，并通过校准和 `atan2` 类运算得到旋转磁场角度。

## 角度检测方式

| 方式 | 输出 | 能力边界 |
|---|---|---|
| 三颗离散 Hall | 三路高低电平 | 通常只判断六个换相扇区 |
| 线性 Hall | 与磁场分量相关的模拟量 | 需要外部信号链和几何设计 |
| 2D/3D Hall 角度 IC | 数字角度、PWM 或模拟量 | 可实现连续绝对角度，性能看具体芯片 |

所以“Hall 精度低”只适用于离散换相 Hall，不能用来概括集成磁编码器。

## 实际应用方案

1. 三颗 Hall 沿电机圆周布置，用于 BLDC 六步换相和启动扇区判断。
2. 轴端单对极磁铁 + 集成 Hall 角度 IC，用于紧凑型绝对编码器。
3. 3D Hall + off-axis 磁铁，用于轴端空间受限或需要容忍位置偏移的结构。

## 选型与测试

关注磁场量程、轴数、角度误差、延迟、更新率、温漂、杂散场抑制、接口和诊断。验证时分别测试静止噪声、全圈误差、磁场强弱、气隙/偏心、温度和电机功率开关干扰。

## 行业调研

- 调研日期：2026-06-23。
- Hall 是成熟且高度集成的磁传感路线，公开产品覆盖换相开关、线性磁场和连续角度检测。
- AKM、Allegro、Melexis 等厂商均有磁位置或 Hall 传感产品；本笔记不以厂商数量推断市场份额。

## 常见误区

- 三路 Hall 与 Hall 角度编码器能力相同：错误，前者通常只给粗扇区。
- 输出 bit 数高就一定准确：错误，磁铁和安装仍会产生系统误差。
- Hall 不适合 FOC：错误，满足精度和延迟的连续角度 Hall 芯片可以服务 FOC。

## 可复习卡片候选

- Q: 为什么不能简单说 Hall 编码器精度低？
  A: 三颗离散 Hall 通常只提供粗换相扇区，但集成 2D/3D Hall 角度芯片可以输出连续绝对角度。
  Source: 用户追问 2026-06-22

## 来源

- [AKM: Magnetic Encoder Tutorial](https://www.akm.com/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/)
- [Allegro: Hall-effect sensor IC technology](https://www.allegromicro.com/en/technologies/hall-effect-sensor-ics)
- [[Projects/电机学/02_Distilled_Notes/02_器件专题/磁编码器学习系统/地图 - 磁编码器学习]]
