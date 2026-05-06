# Day 2：三相桥与 MOS 驱动卡片草稿

```yaml
topic: 电机学
source: 02_Distilled_Notes/Day2_三相桥_MOSFET_栅极驱动.md
status: approved_first_batch
created_at: 2026-05-06
target_deck: 电机学
max_new_cards_per_day: 10
```

## 审核规则

请先在 Obsidian 里看这批卡片，不急着导入 Anki。

保留标准：

- 未来真的会用。
- 问题具体。
- 答案 1-3 句话能说清。
- 一张卡只考一个点。

删除标准：

- 太简单。
- 太泛。
- 一张卡考多个点。
- 现在还没理解，答了也只是死记硬背。

## 第一批建议先导入的 10 张

审核状态：已通过，已生成 CSV：

```text
04_Flashcards/Day2_三相桥_MOS驱动_第一批_Anki.csv
```

### 1. 三相桥的组成

Front:

```text
三相电机驱动为什么通常需要 6 个 MOSFET？
```

Back:

```text
因为 U/V/W 三相各需要一个半桥，每个半桥由高边 MOS 和低边 MOS 组成，所以一共 6 个 MOSFET。
```

Tags:

```text
motor three_phase_bridge mosfet
```

### 2. 半桥的结构

Front:

```text
一个三相桥半桥由哪几部分组成？
```

Back:

```text
一个半桥由一个高边 MOS、一个相输出点和一个低边 MOS 组成。相输出点连接到电机的 U/V/W 某一相。
```

Tags:

```text
motor half_bridge mosfet
```

### 3. 逆变器状态 `1`

Front:

```text
在三相逆变器状态法中，某一相为 `1` 表示什么？
```

Back:

```text
表示这一相的高边 MOS 导通、低边 MOS 关断，该相被接到 VBUS+。
```

Tags:

```text
motor inverter_state
```

### 4. 逆变器状态 `0`

Front:

```text
在三相逆变器状态法中，某一相为 `0` 表示什么？
```

Back:

```text
表示这一相的高边 MOS 关断、低边 MOS 导通，该相被接到 GND。
```

Tags:

```text
motor inverter_state
```

### 5. 状态 `ABC = 100`

Front:

```text
`ABC = 100` 表示三相分别接到哪里，合成磁场大致指向哪里？
```

Back:

```text
A 相接 VBUS+，B/C 相接 GND，合成定子磁场大致指向 A 相。
```

Tags:

```text
motor six_step_commutation
```

### 6. 状态 `ABC = 110`

Front:

```text
`ABC = 110` 表示三相分别接到哪里，合成磁场大致指向哪里？
```

Back:

```text
A/B 相接 VBUS+，C 相接 GND，合成定子磁场大致指向 A/B 中间。
```

Tags:

```text
motor six_step_commutation
```

### 7. 零矢量

Front:

```text
为什么 `000` 和 `111` 在六步换相里不产生有效驱动？
```

Back:

```text
因为三相都被接到同一电位，没有相间电压差，因此不会形成有效驱动电流。
```

Tags:

```text
motor inverter_state svpwm
```

### 8. 直通

Front:

```text
什么是三相桥里的直通？
```

Back:

```text
直通是同一半桥的高边 MOS 和低边 MOS 同时导通，使 VBUS+ 直接通过 MOS 接到 GND，形成近似短路。
```

Tags:

```text
motor half_bridge fault
```

### 9. 死区时间

Front:

```text
死区时间的作用是什么？
```

Back:

```text
死区时间是在上下管切换时留出的短暂空档，用来避免 MOS 开关延迟导致上下管同时导通。
```

Tags:

```text
motor dead_time mosfet
```

### 10. 栅极驱动芯片

Front:

```text
为什么 MCU 不能直接驱动功率 MOSFET？
```

Back:

```text
MCU GPIO 的驱动电流和电压不足，无法可靠快速充放 MOS 栅极，也缺少高边驱动、欠压保护和故障反馈能力。
```

Tags:

```text
motor gate_driver mcu
```

## 第二批暂缓卡片

这些卡片也重要，但建议等第一批复习两天后再导入。

### 11. 高边驱动

Front:

```text
为什么高边 MOS 的驱动比低边 MOS 更麻烦？
```

Back:

```text
因为高边 MOS 的源极接在相输出点，会随着 PWM 在 GND 和 VBUS 附近跳动；要导通高边 MOS，栅极必须比这个跳动的源极更高。
```

Tags:

```text
motor high_side_driver
```

### 12. bootstrap

Front:

```text
bootstrap 自举电路解决什么问题？
```

Back:

```text
它给高边驱动提供一个随相输出点浮动的临时电源，让高边 MOS 的栅极电压能高于它的源极。
```

Tags:

```text
motor bootstrap high_side_driver
```

### 13. MOS 选型

Front:

```text
MOSFET 选型为什么不能只看 Id 电流参数？
```

Back:

```text
因为真实可用电流还受 Vds、Rds_on、Qg、封装热阻、散热条件和开关频率影响，封面电流值往往是在特定散热条件下测得的。
```

Tags:

```text
motor mosfet_selection
```

### 14. 导通损耗

Front:

```text
MOSFET 的导通损耗为什么对大电流电机驱动很敏感？
```

Back:

```text
导通损耗近似为 I² × Rds_on，电流翻倍时损耗约变为 4 倍，所以大电流场景非常吃 Rds_on 和散热设计。
```

Tags:

```text
motor mosfet_loss
```

### 15. 六步和 FOC

Front:

```text
六步换相和 FOC 在定子磁场控制上的核心区别是什么？
```

Back:

```text
六步换相让定子磁场在 6 个离散方向之间跳变；FOC 通过 PWM 精细调节三相电流，让合成磁场更平滑地旋转。
```

Tags:

```text
motor foc six_step_commutation
```
