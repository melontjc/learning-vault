# Anki 安装与复习系统配置

目标：把 Obsidian 里的高密度笔记变成 Anki 卡片，让 Anki 自动排期复习。

## 1. 你需要准备什么

### 必装

1. Anki Desktop  
   官方下载页：<https://apps.ankiweb.net/>

2. AnkiWeb 账号  
   注册地址：<https://ankiweb.net/>

### 可选

| 场景 | 工具 |
|---|---|
| Android 手机复习 | AnkiDroid，免费 |
| iPhone/iPad 复习 | AnkiMobile，官方 iOS App，付费 |
| 只在电脑上复习 | 只装 Anki Desktop 即可 |

## 2. 第一阶段推荐配置

### 2.1 Deck 命名

建议创建一个 Deck：

```text
电机学
```

之后如果主题变多，可以扩展为：

```text
工程::电机学
工程::机器人
学习系统
```

### 2.2 新卡数量

第一周先保守一点：

```text
New cards/day: 10
Maximum reviews/day: 100
```

不要一开始每天 50 张新卡。卡片系统的核心是长期坚持，不是第一天很猛。

### 2.3 FSRS

Anki 新版本支持 FSRS 调度。建议：

```text
Enable FSRS: On
Desired retention: 0.90
```

先用默认参数。等你复习一段时间、有足够记录之后，再优化 FSRS 参数。

官方说明：<https://docs.ankiweb.net/deck-options>

## 3. 每天怎么用

```text
先复习旧卡
再学新内容
最后生成新卡
```

建议每天：

```text
Anki 复习：15-25 分钟
新卡：最多 10 张
错卡记录：1-3 条
```

## 4. 卡片生成流程

```text
高密度笔记
   ↓
Codex 生成卡片草稿
   ↓
你审核并删改
   ↓
Codex 生成 CSV
   ↓
导入 Anki
   ↓
Anki 自动排期
```

## 5. 导入卡片

第一阶段推荐优先使用 `.apkg` 包，因为它不需要手动映射字段。

### 5.1 推荐：导入 APKG

当前 Day 2 第一批卡片包：

```text
E:\Martin company\Learning_Vault\04_Flashcards\Day2_first_batch.apkg
```

导入方式：

```text
双击 .apkg 文件
或由 Codex 用 Anki 打开该文件
```

Anki 弹出确认后，确认导入即可。

### 5.2 备用：导入 CSV

Anki Desktop：

```text
File -> Import
```

选择 CSV 文件后，字段对应：

| CSV 字段 | Anki 字段 |
|---|---|
| Front | Front |
| Back | Back |
| Tags | Tags |
| Source | 可放到 Back 后面，或以后建自定义字段 |

第一阶段为了简单，可以用 Basic note type，只导入 Front/Back；Tags 和 Source 如果导入不顺，先保留在 CSV 里，不影响后续。

## 6. 复习按钮怎么按

| 按钮 | 什么时候按 |
|---|---|
| Again | 没想起来，或答案错了 |
| Hard | 想起来了，但很费劲 |
| Good | 正常想起来 |
| Easy | 太简单，几乎秒答 |

重要原则：

```text
忘了就按 Again，不要为了“好看”按 Hard。
```

如果忘了却按 Hard，Anki 会误以为你只是费劲但记住了，后面排期可能过长。

## 7. 每周错卡回收

每周把最差的 5 张卡拿出来，让 Codex 帮你重写。

常见坏卡原因：

- 问题太泛。
- 答案太长。
- 一张卡考多个点。
- 缺少上下文。
- 概念其实还没理解。

## 8. 当前执行状态

```text
Day 2 卡片草稿：待审核
Anki CSV：待生成
Anki 导入：待完成
每日复习：待开始
```
