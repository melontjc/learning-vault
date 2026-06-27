# 架构 - 04_Flashcards 闪卡

`04_Flashcards` 只放已经审核、准备导入或已经导入 Mochi/Anki 的卡片文件。

卡片候选默认先留在高密度笔记的 `## 可复习卡片候选`。确认值得长期记忆之后，把卡片移动到同一篇笔记的 `## 已审核闪卡`，再导出 CSV 到这里。

## 好卡片标准

- 问题具体。
- 答案短。
- 一张卡只考一个点。
- 优先考判断、区别、因果、应用。
- 避免“请总结全文”这种泛问题。

## Mochi CSV 字段

```csv
Front,Back,Tags,Source
"问题","答案","#topic #project/项目名","来源"
```

## 当前流程

```text
笔记里生成候选卡
   ↓
人工审核：删掉不值得记的卡，修改不清楚的卡
   ↓
把通过的卡移动到 ## 已审核闪卡
   ↓
让我触发导出脚本，生成 *.mochi.csv 到 04_Flashcards
   ↓
导入 Mochi 的项目 Deck
   ↓
每周根据错卡重写
```

导出命令示例：

```bash
python3 System/Tools/mochi_export.py from-note "Projects/电机学/02_Distilled_Notes/01_主线学习/笔记 - D04 - 编码器与位置反馈.md" --project "电机学"
```

## 制卡上限

```text
新主题：最多 10-15 张
普通文章：最多 3-5 张
重要框架：最多 20 张
```
