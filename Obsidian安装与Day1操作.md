# Obsidian 安装与 Day 1 操作

目标：今天只完成一件事，把 `Learning_Vault` 正式打开，并跑通第一天流程。

## 1. 安装 Obsidian

### 官方安装方式

1. 打开官方下载页：<https://obsidian.md/download>
2. 在 Windows 区域选择 `Universal`。
3. 下载完成后，双击 `.exe` 安装文件。
4. 按安装器提示完成安装。
5. 从开始菜单打开 Obsidian。

说明：Obsidian 官方下载页显示 Windows 版本提供 `Universal` 安装包。

## 2. 打开已有 Vault

启动 Obsidian 后，不要新建空 Vault，选择：

```text
Open folder as vault
```

然后选择这个文件夹：

```text
E:\Martin company\Learning_Vault
```

打开后，先点开：

```text
开始这里.md
```

## 3. 第一阶段先不要做的事

今天不要：

- 不买 Obsidian Sync。
- 不装一堆社区插件。
- 不迁移 Anytype。
- 不追求美化主题。
- 不整理历史资料。

先跑通学习闭环。

## 4. 最小必要设置

打开左下角齿轮 `Settings`，建议只改这些。

### Files and links

建议：

```text
Default location for new notes: In the folder specified below
Folder to create new notes in: 00_Inbox
Always update internal links: On
```

这样以后新建笔记默认进入收集箱，移动文件时链接也更稳。

### Core plugins

建议开启：

```text
Templates: On
Canvas: On
Backlinks: On
Graph view: On
```

先不要开太多。

### Templates

如果开启了 Templates，设置：

```text
Template folder location: Templates
Date format: YYYY-MM-DD
Time format: HH:mm
```

## 5. Day 1 操作

### Step 1：打开第一个主题草稿

打开：

```text
00_Inbox/第一个主题草稿.md
```

填写：

```markdown
topic:
goal:
```

再补三段：

```markdown
## 我想学什么

## 为什么现在要学

## 我希望 7 天后能做到什么
```

### Step 2：让 Codex 读取草稿

在聊天里告诉 Codex：

```text
我已经填写好主题草稿，请帮我完成 Day 1。
```

Codex 会读取 `00_Inbox/第一个主题草稿.md`，并补全 AI 先验框架、需要外部资料校准的部分和下一步。

### Step 3：检查 Codex 输出

打开：

```text
00_Inbox/第一个主题草稿.md
```

检查这些区域：

```markdown
## AI 先验框架输出
## 需要外部资料校准的部分
## 下一步
```

### Step 4：只保留 10 个 point

今天不要继续扩写，只确认：

```markdown
## 今天最重要的 10 个 point
```

### Step 5：记录 Day 1 结果

打开：

```text
学习仪表盘.md
```

在 `今日学习记录` 填：

```text
主题：
今天最重要的收获：
我还没弄懂的问题：
需要变成卡片的 point：
明天继续：
```

## 6. Day 1 完成标准

今天完成这三个文件即可：

| 文件 | 完成内容 |
|---|---|
| `00_Inbox/第一个主题草稿.md` | 有主题、目标、AI 框架输出 |
| `学习仪表盘.md` | 有今日学习记录 |
| `7天试运行计划.md` | Day 1 已执行 |

不要急着做卡片。卡片从 Day 5 开始。

## 7. 需要停下来判断的点

如果出现这些情况，先停下来：

| 情况 | 处理 |
|---|---|
| 不知道第一个主题选什么 | 先选最近 7 天最想解决的真实问题 |
| AI 输出太泛 | 要求 AI 用具体案例重讲，并列出反例 |
| 想装插件 | 先等 7 天流程跑完 |
| 想同步手机 | 先本地跑通，再考虑 Obsidian Sync 或其他同步 |
