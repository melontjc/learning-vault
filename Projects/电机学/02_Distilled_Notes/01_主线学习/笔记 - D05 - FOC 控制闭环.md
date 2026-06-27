# 笔记 - D05 - FOC 控制闭环

```yaml
project: 电机学
topic: FOC 控制闭环
learning_goal: 看懂机器人电机模组驱动硬件，具备基础故障排查能力
status: preview
source: 地图 - 电机模组学习 + 笔记 - D02 - 三相桥 MOSFET 与栅极驱动 + 笔记 - D03 - 电流电压温度采样 + 笔记 - D04 - 编码器与位置反馈
created_at: 2026-06-19
review_required: true
review_tool: anki
```

## 阅读导航

- 先抓结论
  - [[#1. 一句话结论|一句话结论]]
  - [[#13. 今天最重要的 15 个 point|15 个重点]]
- 理解主线
  - [[#2. 为什么 Day5 学 FOC|为什么学 FOC]]
  - [[#3. FOC 控制闭环的整体链路|FOC 整体链路]]
  - [[#4. 三层闭环：位置环、速度环、电流环|三层闭环]]
  - [[#5. Clarke/Park：为什么要变到 d/q 坐标|Clarke/Park 和 d/q 坐标]]
  - [[#6. Id/Iq：磁链和转矩怎么分开控制|Id/Iq 怎么分开控制]]
- 看图/工程应用
  - [[#7. 权威图例/视觉锚点|权威图例/视觉锚点]]
  - [[#8. 从电流目标到 PWM：PI、反变换、SVPWM|从电流目标到 PWM]]
  - [[#9. FOC 对硬件的依赖|FOC 对硬件的依赖]]
  - [[#10. 常见异常和排查方向|常见异常和排查]]
- 复习输出
  - [[#11. 自测问题|自测问题]]
  - [[#12. 可复习卡片候选|可复习卡片候选]]
  - [[#14. 已审核闪卡|已审核闪卡]]
  - [[#15. 来源|来源]]
  - [[#16. 下一步|下一步]]

## 1. 一句话结论

FOC 的核心不是“复杂数学”，而是把电流采样和位置反馈放到同一个旋转坐标系里，让控制器能分别控制“产生转矩的电流”和“不该乱来的磁链电流”，再把控制结果通过 SVPWM 变成三相桥的 PWM。

## 2. 为什么 Day5 学 FOC

Day2 到 Day4 已经把硬件输入输出拆开了：

```text
Day2：三相桥负责把直流母线变成三相 PWM 输出
Day3：电流/电压/温度采样告诉 MCU 功率级发生了什么
Day4：位置反馈告诉 MCU 转子在哪里
```

FOC 正好把这三件事接起来：

```text
三相桥 = 执行器
电流采样 = 力用了多少
位置反馈 = 力应该往哪个方向打
FOC = 计算下一拍 PWM 应该怎么打
```

你学习它的目标不是手推全部变换公式，而是能看懂控制框图，并能判断硬件问题为什么会变成抖动、发热、过流或位置不稳。

## 3. FOC 控制闭环的整体链路

一个简化的 sensored FOC 链路：

```text
目标位置/速度/转矩
   -> 位置环/速度环
   -> 生成 Id_ref / Iq_ref
   -> 电流环 PI 控制器
   -> Vd_ref / Vq_ref
   -> 反 Park / SVPWM
   -> 三相桥 PWM
   -> 电机绕组
   -> 电流采样 + 位置反馈
   -> 回到控制器
```

这里最关键的反馈有两个：

| 反馈 | 回答的问题 | 错了会怎样 |
|---|---|---|
| 电流采样 | 现在实际用了多大力 | 转矩不准、过流、发热、电流环震荡 |
| 位置反馈 | 转子现在在哪里 | 电流方向打错、抖动、反冲、力矩弱 |

## 4. 三层闭环：位置环、速度环、电流环

电机模组常见闭环可以先这样理解：

```text
位置环 -> 速度环 -> 电流环 -> PWM -> 三相桥 -> 电机
```

越靠里面，通常越快：

| 闭环 | 控制什么 | 输出什么 | 依赖什么反馈 |
|---|---|---|---|
| 位置环 | 角度/位置误差 | 目标速度或目标转矩 | 编码器/TMR 位置 |
| 速度环 | 转速误差 | 目标转矩或 `Iq_ref` | 位置差分/速度估算 |
| 电流环 | `Id/Iq` 电流误差 | `Vd/Vq` 电压命令 | 相电流采样 + 转子角度 |

电流环是最内层，因为电机转矩和电流关系最直接。位置环如果直接去调 PWM，会绕过电机的电磁动态，控制会很粗糙。

## 5. Clarke/Park：为什么要变到 d/q 坐标

三相电流 `Ia/Ib/Ic` 是交流量，会随着电机旋转不断变化。直接控制它们比较麻烦。

FOC 的做法是换坐标系：

```text
三相静止坐标 abc
   -> Clarke 变换
两相静止坐标 alpha/beta
   -> Park 变换，结合转子电角度 theta_e
随转子旋转的 d/q 坐标
```

直觉是：

```text
站在定子上看：三相电流一直在转，很难控制
站在转子磁场上看：电流可以拆成 d 轴和 q 轴，像直流量一样控制
```

这就是为什么 FOC 需要转子角度。没有角度，Park 变换就不知道坐标系该转到哪里。

## 6. Id/Iq：磁链和转矩怎么分开控制

先建立最重要的工程直觉：

| 轴 | 直觉 | 常见作用 |
|---|---|---|
| d 轴 | 对准转子磁场方向 | 管磁链，很多表贴 PMSM 里常设为 0 |
| q 轴 | 垂直转子磁场方向 | 主要产生转矩 |

对很多表贴永磁同步电机，可以先记：

```text
Id_ref ≈ 0
Iq_ref 决定转矩大小
```

所以你看到 FOC 框图里有两个 PI 电流环，不是为了装复杂，而是为了把两件事分开：

```text
Id 电流环：不要乱改磁链
Iq 电流环：按目标产生转矩
```

如果角度错，原本应该进入 q 轴的电流会混到 d 轴，表现就是电流变大、力矩变弱、发热或抖动。

## 7. 权威图例/视觉锚点

### 图例 1：FOC 总体架构

![MathWorks FOC 总体架构](https://www.mathworks.com/discovery/field-oriented-control/_jcr_content/mainParsys/columns/45601156-c5fb-4952-a3f4-93d0eacc37d2/image_1099151254_cop.adapt.full.medium.jpg/1780916545012.jpg)

图源：[MathWorks: Field-Oriented Control](https://www.mathworks.com/discovery/field-oriented-control.html)

这张图先看颜色和方向：

- 蓝色是控制算法：速度控制、电流参考、电流控制、坐标变换、SVPWM、保护逻辑。
- 灰色是物理系统：位置传感器、电源、逆变器、电机。
- 反馈从 PMSM 回来，变成 `ia/ib/ic`、`theta_e`、`omega`、`vDC`。
- 输出从控制器走向 SVPWM，再变成三相桥栅极信号。

读这张图时，只要抓住一句话：

```text
FOC 是把反馈变成下一拍 PWM 的算法管线。
```

### 图例 2：PMSM FOC 细化框图

![MathWorks PMSM FOC 架构](https://www.mathworks.com/help/mcb/gs/pmsm_foc.png)

图源：[MathWorks: Implement Motor Speed Control by Using FOC](https://www.mathworks.com/help/mcb/gs/implement-motor-speed-control-by-using-field-oriented-control-foc.html)

这张图适合看信号顺序：

1. `Ia/Ib` 先进入 Clarke/Park，变成 `Id/Iq`。
2. `Id/Iq` 和 `Id_ref/Iq_ref` 做比较。
3. 两个 PI 电流控制器输出 `Vd_ref/Vq_ref`。
4. 反 Park + space vector generator 生成 duty cycles。
5. inverter 让三相电机产生实际电流和转矩。

注意 `sin(theta_e)` 和 `cos(theta_e)` 出现在变换模块旁边，这说明位置反馈不是位置环才需要，电流环里的坐标变换也需要它。

### 图例 3：SVM/SVPWM 在 FOC 里的位置

![MathWorks FOC 与 SVM 架构](https://www.mathworks.com/discovery/space-vector-modulation/_jcr_content/mainParsys/columns_2113005584/0c390f97-cb87-4164-90e1-7d26bb45cc97/image_copy_copy_copy.adapt.full.medium.jpg/1780998978311.jpg)

图源：[MathWorks: Space Vector Modulation](https://www.mathworks.com/discovery/space-vector-modulation.html)

SVPWM 不负责决定“要多少转矩”，它负责把控制器算出来的电压矢量变成三相桥能执行的开关时间。

所以你可以把 FOC 后半段记成：

```text
Vd/Vq -> Valpha/Vbeta -> SVPWM -> 三相桥 duty -> 电机绕组电压
```

## 8. 从电流目标到 PWM：PI、反变换、SVPWM

当上层给出 `Id_ref/Iq_ref` 后，电流环做的是误差控制：

```text
Id_error = Id_ref - Id
Iq_error = Iq_ref - Iq
```

两个 PI 控制器把电流误差变成电压命令：

```text
Id_error -> PI -> Vd_ref
Iq_error -> PI -> Vq_ref
```

然后反变换回定子坐标：

```text
Vd/Vq + theta_e -> Valpha/Vbeta
```

最后 SVPWM 把电压矢量变成三相桥的 duty：

```text
Valpha/Vbeta -> duty_U / duty_V / duty_W
```

三相桥真正执行的是 duty，不是 d/q 电流。d/q 只是控制器内部更好算的坐标。

## 9. FOC 对硬件的依赖

FOC 看起来像软件算法，但它很吃硬件质量。

| 硬件/信号 | FOC 依赖它做什么 | 异常影响 |
|---|---|---|
| 相电流采样 | 计算 `Id/Iq` | 电流环错、转矩不准、过流误报 |
| 位置反馈 | 计算电角度 `theta_e` | Park 变换错、电流打偏、抖动 |
| 母线电压 `Vdc` | 判断调制上限和保护 | 高速无力、过压/欠压误判 |
| 三相桥 | 按 duty 执行电压矢量 | 输出畸变、MOS 发热、直通风险 |
| 栅极驱动 | 可靠开关 MOS | 死区异常、bootstrap 异常、fault |
| ADC/PWM 定时 | 对齐采样和更新 | 电流延迟、噪声大、环路震荡 |

所以排查 FOC 问题时，不要一上来只调 PI 参数。先确认电流采样、角度、相序、PWM 和功率级是可信的。

## 10. 常见异常和排查方向

| 现象 | 常见方向 | 优先检查 |
|---|---|---|
| 电机上电抖动 | 角度 offset、编码器方向、相序错误 | 手动转轴看角度，低电流对齐 |
| 电流大但没力 | `theta_e` 错，`Iq` 打偏到 `Id` | 极对数、offset、相序 |
| 低速爬行不稳 | 角度噪声、电流采样噪声、速度估算差 | 编码器原始角度、电流波形 |
| 高速无力 | Vdc 不足、SVPWM 饱和、反电动势限制 | 母线电压、调制比、field weakening |
| MOS 发热 | 电流环失真、死区/驱动问题、实际电流过大 | 相电流、栅极波形、温升 |
| 过流误报 | 采样零点、放大倍数、ADC 时机 | 零点偏置、采样窗口、滤波 |
| 位置跳变后冲击 | 编码器通信/磁场异常 | SPI/I2C 错误、磁铁安装、线缆 |

一个实用排查顺序：

```text
先看原始角度是否连续
再看相电流采样是否可信
再看相序/编码器方向/offset
再看 PWM 和栅极波形
最后再调 PI 参数
```

## 11. 自测问题

1. 为什么 FOC 需要同时依赖电流采样和位置反馈？
2. 为什么要把 `Ia/Ib/Ic` 变换到 `Id/Iq`？
3. d 轴和 q 轴的工程直觉分别是什么？
4. 为什么表贴 PMSM 里常见 `Id_ref = 0`？
5. `Iq` 和电机转矩有什么关系？
6. SVPWM 在 FOC 中负责什么，不负责什么？
7. 角度 offset 错为什么会导致电流大但没力？
8. 为什么 FOC 问题不能一开始只调 PI？
9. 母线电压 `Vdc` 对 FOC 有什么影响？
10. 如果低速抖动，你会按什么顺序排查？

## 12. 可复习卡片候选

- Q: FOC 的核心目的是什么？
  A: 把电流采样和位置反馈放到随转子旋转的 d/q 坐标系中，分别控制磁链电流和转矩电流，再通过 SVPWM 输出三相 PWM。
  Tags: motor foc control_loop
  Source: D05 - FOC 控制闭环
- Q: FOC 为什么需要转子角度？
  A: Park 变换需要转子电角度，把静止坐标下的电流变到随转子旋转的 d/q 坐标系；角度错会让电流方向打偏。
  Tags: motor foc encoder
  Source: D05 - FOC 控制闭环
- Q: d 轴和 q 轴分别可以怎么理解？
  A: d 轴对准转子磁场，主要和磁链相关；q 轴垂直转子磁场，主要产生转矩。
  Tags: motor dq_axis foc
  Source: D05 - FOC 控制闭环
- Q: 为什么表贴 PMSM 里常见 `Id_ref = 0`？
  A: 因为表贴永磁电机通常不需要额外 d 轴电流来产生转矩，设为 0 可以减少无效电流和发热。
  Tags: motor pmsm foc
  Source: D05 - FOC 控制闭环
- Q: SVPWM 在 FOC 中负责什么？
  A: 它把控制器算出的电压矢量转换成三相桥的 duty cycle，让逆变器能执行目标电压。
  Tags: motor svpwm inverter
  Source: D05 - FOC 控制闭环
- Q: 角度 offset 错通常会带来什么现象？
  A: 电流方向打偏，可能表现为抖动、电流大但力矩弱、发热或过流保护。
  Tags: motor foc fault
  Source: D05 - FOC 控制闭环

## 13. 今天最重要的 15 个 point

1. FOC 是把电流和位置反馈转成下一拍 PWM 的控制管线。
2. 电流采样回答“用了多大力”，位置反馈回答“力该往哪打”。
3. 三相桥执行的是 duty，d/q 坐标只是控制器内部更好算的表达方式。
4. Clarke 变换把三相静止坐标变成两相静止坐标。
5. Park 变换结合转子角度，把电流变到随转子旋转的 d/q 坐标。
6. d 轴对准转子磁场，q 轴垂直转子磁场。
7. q 轴电流主要产生转矩。
8. 表贴 PMSM 里常见 `Id_ref = 0`，`Iq_ref` 决定目标转矩。
9. 两个 PI 电流环分别控制 `Id` 和 `Iq`。
10. 反 Park 和 SVPWM 把 `Vd/Vq` 变回三相桥可执行的 PWM。
11. FOC 的角度错误会把电流矢量打偏，造成发热、抖动和力矩弱。
12. 电流采样错误会让电流环相信错误反馈。
13. 母线电压影响调制上限和高速输出能力。
14. FOC 问题排查要先看硬件反馈是否可信，再调控制参数。
15. Day6 要把这些现象落到保护电路和故障排查路径里。

## 14. 已审核闪卡

> 只把人工审核通过、准备导出到 Mochi 的卡片放到这里。导出脚本只读取这个区域，不读取候选区。

## 15. 来源

- [MathWorks: Field-Oriented Control](https://www.mathworks.com/discovery/field-oriented-control.html)
- [MathWorks: Implement Motor Speed Control by Using Field-Oriented Control](https://www.mathworks.com/help/mcb/gs/implement-motor-speed-control-by-using-field-oriented-control-foc.html)
- [MathWorks: Space Vector Modulation](https://www.mathworks.com/discovery/space-vector-modulation.html)
- [TI: Sensored Field Oriented Control of 3-Phase Permanent Magnet Synchronous Motors Using TMS320F2837x](https://www.ti.com/lit/an/sprabz0/sprabz0.pdf)

## 16. 下一步

Day6 进入保护电路和故障排查。重点是把前几天学过的硬件和控制链路变成排查顺序：

```text
电机不转
抖动
发热
过流
位置跳变
```

Day6 不再单独学一个新模块，而是把“电源、三相桥、采样、位置反馈、FOC”串成一套问题定位路径。
