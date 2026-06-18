# 补充 - TMR 磁环与磁场感知

```yaml
project: 电机学
topic: TMR 磁编码器
type: supplement
map_linked: false
learning_goal: 看懂机器人电机模组驱动硬件，具备基础故障排查能力
status: supplement
created_at: 2026-06-17
review_required: false
review_tool: anki
```

## 为什么单独补充

这篇不放进主学习地图。它是 Day4 位置反馈的器件级补充，用来回答一个更具体的问题：

```text
TMR 编码器里的磁环/磁铁到底长什么样？
TMR 芯片又是怎么把磁场变化变成角度信号的？
```

先抓住一句话：

> 磁环负责制造随转轴旋转的磁场方向，TMR 传感器负责感知这个磁场方向；TMR 元件内部的电阻会随磁场方向改变，芯片再把两路相差 90 度的信号算成角度。

## 先分清：磁环不是 TMR

TMR 是传感器技术，磁环/磁铁是被测目标。

```text
电机轴/转子
  ↓ 带着磁环或轴端磁铁旋转
旋转磁场
  ↓ 被固定在 PCB 上的 TMR 芯片感知
TMR 电阻变化
  ↓ 变成 sin/cos 电压
MCU/芯片计算 atan2
  ↓ 得到机械角度
```

如果你在电机模组里看到“磁环 + TMR”，通常可以先想成：

- 旋转部分：磁环、轴端磁铁、磁钢。
- 固定部分：PCB、TMR 芯片、供电滤波、通信接口。
- 关键装配：同轴度、气隙、磁化方向、外部磁场干扰。

## 磁环/磁铁的两种典型构造

### 1. 单对极轴端磁铁或环形磁铁

这是绝对角度传感里最容易建立直觉的结构。磁铁虽然可以是圆柱或环形，但磁化方式像一根横穿圆心的条形磁铁：

```text
俯视图：单对极 diametric magnetization

       NNNNN
    NNN     SSS
   NN         SS
   NN   轴心   SS
    NNN     SSS
       SSSSS
```

轴转动时，N/S 方向跟着转。固定在旁边或轴端下方的传感器看到的是一个旋转的磁场向量。

```text
机械角度 0°   -> 磁场向右
机械角度 90°  -> 磁场向上
机械角度 180° -> 磁场向左
机械角度 270° -> 磁场向下
```

这种结构适合做 0-360° 绝对角度，因为一圈内磁场方向只转一圈，不容易天然重复。

### 2. 多极磁环

多极磁环是在圆周上交替磁化多个 N/S 极，像一圈磁性齿：

```text
俯视图：多极 ring magnet

       N  S  N  S
    S             N
  N       轴心      S
    S             N
       N  S  N  S
```

它适合增量式或高分辨率检测，因为每经过一对 N/S 极，传感器就能看到一次周期性变化。

但要注意：

```text
单对极：一机械圈 = 一个磁场周期，天然适合绝对角度
多对极：一机械圈 = 多个磁场周期，单独看一个传感器会有周期重复
```

所以多极磁环如果要做全圈绝对位置，通常还需要计数、索引、多轨编码或额外位置判断，否则只能知道“当前在某个磁极周期里的角度”。

## 图例 1：磁编码器的基本结构

![AKM 磁编码器结构图](https://www.akm.com/content/www/akm/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/_jcr_content/root/responsivegrid/layoutcontainer_copy/akm_core_image.coreimg.png/1636443810668/r600-encoder-base-fig5-1.png)

图源：[AKM Magnetic Encoder Tutorial](https://www.akm.com/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/)

这张图对应最常见的 shaft-end 结构：

```text
电机轴
  ↓
轴端磁铁
  ↓ 隔着气隙
磁传感器芯片
  ↓
PCB
```

这个结构的核心不是“接触测量”，而是“磁场隔空测量”。好处是没有机械磨损；代价是它非常吃装配质量。

## 图例 2：磁化方向和传感器检测方向

![AKM 磁铁与传感器检测方向](https://www.akm.com/content/www/akm/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/_jcr_content/root/responsivegrid/layoutcontainer_copy/akm_core_image_copy_1633054925.coreimg.png/1636443810869/r600-encoder-base-figure6-6a.png)

图源：[AKM Magnetic Encoder Tutorial](https://www.akm.com/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/)

看这张图时注意三件事：

1. 磁铁固定在旋转轴上。
2. 传感器固定在 PCB 上，不跟着转。
3. 轴转动时，传感器位置附近的磁场方向发生变化。

这就是编码器的本质：不是直接看轴，而是看“轴带来的磁场变化”。

## TMR 元件内部怎么感知磁场

TMR 元件可以先理解成一个会被磁场方向影响的可变电阻。

它的简化层结构是：

```text
上电极
自由磁层 free layer      <- 会跟随外部磁场方向转
超薄绝缘隧穿层 barrier   <- 约纳米级，电子通过隧穿效应通过
固定磁层 pinned layer    <- 磁化方向被固定
下电极
```

关键关系：

```text
free layer 和 pinned layer 方向接近平行
  -> 电阻小

free layer 和 pinned layer 方向接近反平行
  -> 电阻大

方向在中间变化
  -> 电阻连续变化
```

所以当外部磁场转动时：

```text
磁场方向变化
  -> free layer 磁化方向跟着变
  -> free 与 pinned 的夹角变化
  -> TMR 电阻变化
  -> 电桥输出电压变化
```

## 图例 3：TMR 阻值随磁场角度变化

![TDK TMR 角度传感原理](https://product.tdk.com/system/files/pov_tmr-angle-sensors_tmr00004_en.png)

图源：[TDK TMR Sensors Product Overview](https://product.tdk.com/en/techlibrary/productoverview/tmr-angle-sensors.html)

这张图特别适合抓住 TMR 的核心：

- 固定层方向不变。
- 自由层跟随外部磁场方向变化。
- 两层方向夹角变了，电阻就变。
- 电阻变化不是最终答案，还要通过电桥和算法变成角度。

## 为什么要两组桥：sin/cos

单个 TMR 电阻只会告诉你“它对某个方向敏感时电阻变了”。要算完整角度，需要两组相差 90 度的方向信息。

TMR 角度传感器常见结构是：

```text
X 方向 TMR 电桥 -> 输出 sin 或 cos 类信号
Y 方向 TMR 电桥 -> 输出 cos 或 sin 类信号
X/Y 敏感方向相差 90°
```

简化成波形：

```text
角度：  0°    90°   180°  270°  360°
X：     0     +1     0     -1     0
Y：     +1     0    -1      0    +1
```

MCU 或传感器内部用：

```text
angle = atan2(Y, X)
```

这样就能把两路信号合成 0-360° 的角度。

## 从磁环到角度的完整链路

```mermaid
flowchart LR
    shaft["电机轴旋转"] --> magnet["磁环/轴端磁铁旋转"]
    magnet --> field["传感器处磁场方向变化"]
    field --> free["TMR free layer 跟随磁场"]
    free --> resistance["TMR 电阻随夹角变化"]
    resistance --> bridge["X/Y 惠斯通电桥"]
    bridge --> signals["sin/cos 差分电压"]
    signals --> atan["atan2 或 CORDIC"]
    atan --> angle["机械角度"]
    angle --> foc["FOC 电角度换算"]
```

这个链路里任何一段出问题，最终都会表现成位置反馈异常。

## 环形磁铁的安装位置

### 1. On-axis：轴端正对传感器

```text
        电机轴
          |
       [磁铁]
          |
       气隙
          |
      [TMR 芯片]
        PCB
```

优点：

- 磁场模型简单。
- 角度误差相对容易控制。
- 适合绝对式角度检测。

缺点：

- 占用轴端空间。
- 如果电机要中空走线或集成减速器，轴端可能不好放。

### 2. Off-axis / side-read：侧向读环形磁铁

```text
    [环形磁铁套在轴上]  -> 跟着轴转
            |
       侧边放 TMR 芯片
            |
          PCB
```

优点：

- 不占用轴端。
- 更容易塞进紧凑电机模组。

缺点：

- 对传感器位置、气隙、径向偏移更敏感。
- X/Y 幅值可能不一致，需要校准或补偿。
- 磁场方向可能和磁铁旋转方向存在相位/方向关系变化。

NVE 的 off-axis 应用说明里就专门讨论了环形磁铁和传感器偏置放置时，磁通方向、相位和安装位置对角度输出的影响。

## 图例 4：多极磁环编码器

![Dynapar 多极磁环编码器示意](https://www.dynapar.com/hs-fs/hubfs/uploadedImages/_Site_Root/technology/encoder_basics/magnetic-encoder-sensor.jpg?name=magnetic-encoder-sensor.jpg&width=300)

图源：[Dynapar Magnetic Encoders](https://www.dynapar.com/knowledge/encoder-basics/encoder-technology/magnetic-encoders)

这类图里的重点是：

- 圆盘或磁环上有一圈交替磁极。
- 传感电路固定不动。
- 磁极经过传感器时产生周期信号。
- 极对数越多，周期越多，但全圈绝对位置也更容易出现重复歧义。

## 为什么磁场强度不是越大越好

磁传感器通常要求磁场落在一个合适范围内。

磁场太弱：

- 信号幅值小。
- 噪声占比变大。
- 角度抖动增加。

磁场太强：

- 传感器可能进入非理想区域。
- 磁场分布非线性更明显。
- 安装误差造成的角度误差可能变大。

真正要追求的是：

```text
磁场强度够用
X/Y 信号幅值接近
磁场方向随旋转平滑变化
温度和振动下仍稳定
```

## 和机器人电机模组的关系

机器人关节里的 TMR/磁编码器常常要面对几个现实问题：

1. 结构很紧凑，传感器和磁铁空间小。
2. 电机相线和功率板噪声强。
3. 低速大扭矩时需要稳定角度。
4. 上电时不能乱转找零。
5. 温升和振动会改变气隙、偏心和磁场环境。

所以看一个 TMR 位置反馈方案，不要只问“芯片多少 bit”，还要问：

- 磁环是单对极还是多极？
- 磁化方向是什么？
- 传感器是轴端读还是侧向读？
- 气隙推荐范围是多少？
- 磁场强度范围是多少？
- 是否有温度补偿、幅值补偿、线性化校准？
- 接口是否有 CRC 或错误检测？
- 结构振动后角度是否仍稳定？

## 常见误区

### 误区 1：TMR 直接测轴的位置

不是。TMR 测的是磁场方向或磁场相关分量，轴的位置是通过磁铁和磁场间接推出来的。

### 误区 2：磁环极数越多越好

不一定。多极可以提高增量信号周期数，但也会带来全圈角度重复问题。绝对位置、极对数、算法和机械结构要一起看。

### 误区 3：分辨率等于精度

不等于。输出 16 bit 只是数值分得细，磁铁偏心、气隙错误、X/Y 幅值不匹配、温漂和噪声都会造成真实角度误差。

### 误区 4：磁铁越强越好

不是。磁场要在芯片推荐范围内，太弱噪声大，太强也可能造成非线性或饱和问题。

### 误区 5：只要传感器正常，FOC 就一定正常

不一定。FOC 还需要编码器方向、零位 offset、电机相序、极对数都匹配。

## 排查角度异常时怎么用这篇

如果电机出现位置跳变、低速抖动、上电反冲、电流大但没力，可以按这个顺序查：

1. 静止读取原始角度，确认是否稳定。
2. 手动慢转一圈，确认角度是否连续单调。
3. 看一圈后是否回到接近原值。
4. 检查磁铁/磁环是否偏心、松动、破裂、装反。
5. 检查气隙是否在 datasheet 推荐范围内。
6. 检查传感器供电、去耦、电源噪声。
7. 检查 SPI/I2C/ABZ/PWM 接口是否有丢帧或毛刺。
8. 检查编码器方向、零位 offset、极对数、电机相序。

## 可复习卡片候选

- Q: TMR 编码器里，磁环和 TMR 传感器分别负责什么？
  A: 磁环负责随轴旋转并制造变化的磁场方向；TMR 传感器固定在 PCB 上，感知磁场方向并转换成电信号。
- Q: TMR 元件为什么能感知磁场方向？
  A: 外部磁场会改变自由磁层方向，使它和固定磁层的夹角变化，进而改变 TMR 元件电阻。
- Q: 为什么 TMR 角度传感器通常需要两组相差 90 度的电桥？
  A: 两组桥输出 sin/cos 类信号，才能用 `atan2(Y, X)` 计算完整 0-360° 角度。
- Q: 单对极磁铁和多极磁环的关键区别是什么？
  A: 单对极一圈通常对应一个磁场周期，适合绝对角度；多极一圈有多个周期，适合增量或高分辨率，但会有周期重复。
- Q: 磁编码器为什么怕磁铁偏心和气隙不对？
  A: 因为传感器测的是磁场，偏心和气隙会改变传感器处的磁场幅值、方向和线性度。
- Q: 磁场强度为什么不是越大越好？
  A: 传感器需要磁场落在推荐范围内；太弱噪声大，太强可能非线性或饱和。
- Q: TMR 角度信号最终怎么变成角度？
  A: TMR 电阻变化进入 X/Y 电桥，形成 sin/cos 电压，再通过 `atan2` 或 CORDIC 算出角度。

## 仍不确定的问题

需要结合具体产品 datasheet 或实物图继续确认：

- 你工作中常见电机模组用的是单对极轴端磁铁，还是多极环形磁铁。
- 磁铁材料是 NdFeB、SmCo 还是铁氧体。
- TMR 芯片要求的磁场强度范围和推荐气隙。
- 是否有双通道冗余、CRC、线性化补偿和温度补偿。
- 机器人关节里磁环与电机主磁钢、相线、电源板之间的磁干扰路径。

## 来源与图例

- [TDK: TMR Angle Sensor Guide](https://product.tdk.com/en/products/sensor/angle/tmr-angle/technote/menu.html)
- [TDK: TMR Sensors Product Overview](https://product.tdk.com/en/techlibrary/productoverview/tmr-angle-sensors.html)
- [AKM: Principle and advantages of magnetic encoder](https://www.akm.com/global/en/products/rotation-angle-sensor/tutorial/magnetic-encoder/)
- [Allegro: TMR for 2D Angle Sensing, AN119](https://www.allegromicro.com/-/media/files/application-notes/an119-tmr-for-2d-angle-sensing.pdf?sc_lang=en)
- [NVE: Off-Axis Angle Sensing with NVE Angle Sensors](https://www.nve.com/Downloads/SB-SA-02_Off-Axis-Angle-Sensing.pdf)
- [TI: Achieving Highest System Angle Sensing Accuracy](https://www.ti.com/lit/pdf/sbaa539)
- [Dynapar: Magnetic Encoders](https://www.dynapar.com/knowledge/encoder-basics/encoder-technology/magnetic-encoders)
