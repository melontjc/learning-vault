# 地图 - D02 - 三相桥 MOSFET 与栅极驱动

```yaml
project: 电机学
topic: 电机学
learning_goal: 看懂机器人电机模组驱动硬件，具备基础故障排查能力
status: map
```

```mermaid
flowchart LR
    root["三相桥与 MOS 驱动"]:::root

    root --> bridge["三相逆变桥"]:::group1
    bridge --> half["三个半桥"]:::item1
    half --> u["U 相：UH + UL"]:::leaf
    half --> v["V 相：VH + VL"]:::leaf
    half --> w["W 相：WH + WL"]:::leaf
    bridge --> states["半桥状态"]:::item1
    states --> one["1：高边 ON，接 VBUS+"]:::leaf
    states --> zero["0：低边 ON，接 GND"]:::leaf
    states --> xstate["X：上下管同开，禁止"]:::leaf
    states --> nstate["N：上下管同关，悬空"]:::leaf
    bridge --> output["三相输出"]:::item1
    output --> uvw["U/V/W 接电机绕组"]:::leaf
    output --> pwm_avg["PWM 形成等效电压"]:::leaf

    root --> comm["六步状态"]:::group7
    comm --> s100["100：指向 A"]:::item7
    comm --> s110["110：指向 A/B 中间"]:::item7
    comm --> s010["010：指向 B"]:::item7
    comm --> s011["011：指向 B/C 中间"]:::item7
    comm --> s001["001：指向 C"]:::item7
    comm --> s101["101：指向 C/A 中间"]:::item7

    root --> safety["安全开关"]:::group2
    safety --> shoot["直通"]:::item2
    shoot --> short["VBUS+ -> MOS -> GND"]:::leaf
    shoot --> damage["过流/发热/击穿"]:::leaf
    safety --> deadtime["死区时间"]:::item2
    deadtime --> delay["覆盖 MOS 开关延迟"]:::leaf
    deadtime --> tradeoff["太短直通，太长畸变"]:::leaf

    root --> driver["栅极驱动芯片"]:::group3
    driver --> level["电平转换"]:::item3
    driver --> charge["栅极充放电"]:::item3
    driver --> highside["高边驱动"]:::item3
    highside --> boot["bootstrap 自举"]:::leaf
    highside --> floating["悬浮驱动电源"]:::leaf
    driver --> protect["保护与反馈"]:::item3
    protect --> uvlo["欠压保护"]:::leaf
    protect --> fault["Fault 信号"]:::leaf

    root --> mos["MOSFET 选型"]:::group4
    mos --> voltage["Vds 耐压"]:::item4
    mos --> current["Id 电流"]:::item4
    mos --> rdson["Rds_on 导通电阻"]:::item4
    mos --> qg["Qg 栅极电荷"]:::item4
    mos --> thermal["封装/热阻"]:::item4
    mos --> threshold["Vgs(th) 不能当导通电压"]:::item4

    root --> loss["损耗与发热"]:::group5
    loss --> conduction["导通损耗"]:::item5
    conduction --> i2r["P ≈ I² × Rds_on"]:::leaf
    loss --> switching["开关损耗"]:::item5
    switching --> freq["受开关频率影响"]:::leaf
    switching --> speed["受开关速度影响"]:::leaf
    loss --> gate_res["栅极电阻"]:::item5
    gate_res --> emi["小：快但 EMI 大"]:::leaf
    gate_res --> heat["大：慢但损耗高"]:::leaf

    root --> debug["故障排查"]:::group6
    debug --> nospin["电机不转"]:::item6
    nospin --> vbus["查 VBUS"]:::leaf
    nospin --> en["查使能/PWM"]:::leaf
    nospin --> gatewave["查栅极波形"]:::leaf
    debug --> overcurrent["上电过流"]:::item6
    overcurrent --> mos_short["查 MOS 短路"]:::leaf
    overcurrent --> shoot_logic["查上下管逻辑"]:::leaf
    debug --> heatfault["MOS 发热"]:::item6
    heatfault --> driveweak["查驱动不足"]:::leaf
    heatfault --> cooling["查散热路径"]:::leaf

    classDef root fill:#111827,stroke:#38bdf8,color:#ffffff,stroke-width:2px;
    classDef group1 fill:#ff6b6b,stroke:#ff6b6b,color:#111827,stroke-width:1px;
    classDef group2 fill:#fb923c,stroke:#fb923c,color:#111827,stroke-width:1px;
    classDef group3 fill:#f59e0b,stroke:#f59e0b,color:#111827,stroke-width:1px;
    classDef group4 fill:#10b981,stroke:#10b981,color:#111827,stroke-width:1px;
    classDef group5 fill:#60a5fa,stroke:#60a5fa,color:#111827,stroke-width:1px;
    classDef group6 fill:#a78bfa,stroke:#a78bfa,color:#111827,stroke-width:1px;
    classDef group7 fill:#f43f5e,stroke:#f43f5e,color:#111827,stroke-width:1px;
    classDef item1 fill:#3f1f23,stroke:#ff6b6b,color:#ffffff,stroke-width:1px;
    classDef item2 fill:#3b2618,stroke:#fb923c,color:#ffffff,stroke-width:1px;
    classDef item3 fill:#3a2a12,stroke:#f59e0b,color:#ffffff,stroke-width:1px;
    classDef item4 fill:#15352d,stroke:#10b981,color:#ffffff,stroke-width:1px;
    classDef item5 fill:#172a46,stroke:#60a5fa,color:#ffffff,stroke-width:1px;
    classDef item6 fill:#2c2346,stroke:#a78bfa,color:#ffffff,stroke-width:1px;
    classDef item7 fill:#3a1621,stroke:#f43f5e,color:#ffffff,stroke-width:1px;
    classDef leaf fill:#202020,stroke:#4b5563,color:#ffffff,stroke-width:1px;
```

## 下一步

Day 3：电流、电压、温度采样。
