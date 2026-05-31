# 知识积累模块 / Knowledge Accumulation

>记录每次稿件修改中学习到的领域知识，供后续写作调用。
> 当前阶段：简单 Markdown 文件（无结构化元数据）
> 未来升级路径：见末尾「演进计划」

---

## 目录结构

```
knowledge/
├── README.md          ← 本文件
└── *.md               ← 各知识条目（每条一个文件）
```

---

## 原文来源关联

**每条知识必须有原文支撑**，原文存于同级的 `../source_materials/` 目录。

```
knowledge/
  └── 每条知识条目中注明：
      cited_refs: [Author2024, ...]
           ↓
     关联到 ../source_materials/01_text_excerpts/author2024.md
           └── contains: 原文 + 出处页码
```

详见 `../source_materials/index.md`。

## 命名规范

文件名格式：`YYYY-MM-DD-<简短slug>.md`

示例：
- `2026-05-31-ca-specificity-meaning.md`
- `2026-05-31-methyl-donor-role-in-JH.md`

---

## 写作时如何调用

当你提到一处修改的动机时，我会将相关知识记录到本目录。

**调用方式（我来执行）：**
1. 写新章节前，先搜索本目录关键词
2. 找到相关知识条目，读取引用
3. 在新章节中调用，或发现矛盾时更新条目

---

## 内容模板

每个知识条目文件内容如下：

```markdown
---
id: auto-generated-from-date
concept: 一句话概括这个概念
learned_from: 来自哪次讨论/修改
date: YYYY-MM-DD
---

## 核心内容
（此处记录详细知识）

## 关联文献
- Author (Year):关键发现

## 关联概念
- 相关知识条目标题 / 文件名
```

---

## source_materials 子目录

```
../source_materials/
├── index.md               ← 总索引
├── 01_text_excerpts/      ← 文献文字摘录（命名：第一作者+年份.md）
├── 02_figures/            ← 文献图片截图（命名：第一作者+年份-FigX.png）
└── 03_papers/             ← PDF原文（可选）
```

详见 `../source_materials/index.md`。

---

### 第三阶段（计划中）：中央索引
增加 `notes/knowledge/index.md`，按标签/主题聚合所有条目，
提供全局导航视图。

### 为什么要分阶段
- 第二/三阶段不需要迁移内容，只需在现有文件上加 frontmatter
- 当知识积累到一定量（>20篇）时，混乱感会自然显现，届时再加元数据收益最高
- 保持"先跑通，再优化"的节奏