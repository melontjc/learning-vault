# 模板 - Mochi 卡片

用途：把高密度笔记里的已审核闪卡导出成 Mochi 可导入 CSV。

候选卡先留在笔记里的 `## 可复习卡片候选`；人工审核通过后，再移动到同一篇笔记的 `## 已审核闪卡`。导出脚本只读取 `## 已审核闪卡`。

## 审核标准

- 问题具体。
- 答案短，控制在 1-3 句话。
- 一张卡只考一个点。
- 优先考区别、因果、判断、应用。
- 不值得长期记忆的点不要做卡。

## 笔记内格式

```markdown
## 可复习卡片候选

- Q:
  A:
  Tags:
  Source:

## 已审核闪卡

- Q:
  A:
  Tags:
  Source:
```

## 导出命令

```bash
python3 System/Tools/mochi_export.py from-note "Projects/电机学/02_Distilled_Notes/01_主线学习/笔记 - D04 - 编码器与位置反馈.md" --project "电机学"
```

输出文件会进入该项目的 `04_Flashcards`，文件名形如：

```text
卡片 - D04 - 编码器 TMR 与位置反馈.mochi.csv
```

## CSV 字段

```csv
Front,Back,Tags,Source
"问题","答案","#topic #project/项目名","来源"
```
