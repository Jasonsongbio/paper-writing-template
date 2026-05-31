# 原文来源索引 / Source Materials Index

> 保存所有修改讨论中引用的原始证据，原样保存，不做二次加工。
> 原文是最原始的锚点，所有知识提炼均需溯源至此。

---

## 目录结构

```
source_materials/
├── index.md               ← 本文件：总索引
├── 01_text_excerpts/      ← 文献文字摘录
├── 02_figures/            ← 文献图片截图
├── 03_papers/             ← PDF原文（可选）
└── README.md              ← 本目录使用说明
```

---

## 按论文索引

| 论文 | 年份 | 期刊 | 本项目中用于 | 原文位置 |
|------|------|------|------------|----------|
| （待填充） | | | | |

---

## 使用规范

1. **原文摘录文件命名**：`第一作者+年份.md`
   - 示例：`liu2019.md`、`wang2023.md`
2. **截图文件命名**：`第一作者+年份-FigX.png`
   - 示例：`smith2022-Fig3.png`
3. **每个摘录文件必须包含**：
   - `paper:` 论文全名
   - `year:` 年份
   - `journal:` 期刊名
   - `cited_in:` 关联的知识条目路径
   - `pages:` 原文页码范围
   - `location:` 原文在论文中的位置（章节/段落）
   - 原文摘录（引用格式：`> "..."`）
4. **摘录原则**：
   - 只摘录与你修改相关的段落
   - 保留原文措辞，不做改写
   - 附上你的理解注释（可选，供你参考）

---

## 原文文件模板

```markdown
---
paper: 作者全名
year: 年份
journal: 期刊名
title: 论文标题
cited_in: ../knowledge/YYYY-MM-DD-xxx.md
pages: 页码
location: 章节, 段落/图表编号
---

## 原文摘录

> "此处引用原文，保留原词原句"

## 出处页码
p. X（来自原文第X页）

## 我的理解

（可选，供你参考）
```

---

## 关联关系

```
知识条目 (notes/knowledge/*.md)
  └── cited_refs: [Author2024, ...]
       ↓
  关联到 source_materials/01_text_excerpts/author2024.md
       └── contains: 原文 + 出处页码 + 截图
```

**每次提炼新知识时，必须在对应的 source_materials 中有原文支撑。**