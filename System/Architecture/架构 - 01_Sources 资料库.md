# 架构 - 01_Sources 资料库

`01_Sources` 只保存长期复用的资料卡，不保存完整复制粘贴的大段内容。

普通文章、一次性链接、临时视频，直接放在对应笔记的“来源”部分即可。只有满足下面条件之一，才单独建资料卡：

- 官方文档、datasheet、论文、标准、年报、招股书、SEC/FINRA/IRS 等权威来源。
- 会被多篇笔记反复引用。
- 能校准 AI 可能过时、容易编错或需要精确出处的信息。
- 提供关键案例、数据、反例或操作步骤。

## 资料卡字段

```yaml
title:
source_type: url | pdf | youtube | audio | book | course | paper | filing | datasheet
source_url:
author:
date:
saved_at:
topic:
status: unread | skimmed | distilled | archived
confidence: high | medium | low
```

## 不收什么

- 只是标题党但没有信息密度的文章。
- 重复讲同一个概念的低质量内容。
- “也许以后会看”的囤积型链接。
