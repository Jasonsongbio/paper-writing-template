# 模板说明 / Template Documentation

> 本文档是 paper-writing-template 的完整说明，包含框架设计、目录规范、操作流程和迁移指南。
> 阅读顺序建议：先读 README.md 快速上手，再读本文档深入理解。

---

## 一、框架设计理念

### 1.1 核心比喻：培养博士生

把 AI 当作一个可以培养的博士生：
- 它会越老越值钱，不会毕业、不会离职
- 每一次修改讨论都是教学，AI 从中学习领域知识
- 最终，它能独立完成大部分写作任务

### 1.2 三个核心模块

```
┌─────────────────────────────────────┐
│            写作流程（驱动引擎）        │
└─────────────────────────────────────┘
                    ↓
      ┌───────────┴───────────┐
       ↓                      ↓
┌──────────────┐    ┌──────────────────────┐
│  知识积累     │    │  风格统一           │
│ (knowledge/) │    │  (style_guide.md)   │
└──────────────┘    └──────────────────────┘
       ↓
┌──────────────────────────────────────┐
│  原文来源 (source_materials/) │
│  文献原文摘录、图片截图、PDF           │
└──────────────────────────────────────┘
```

---

## 二、目录结构详解

### 2.1 `manuscript/` — 论文正文

| 文件 | 说明 | 格式 |
|------|------|------|
| `concept.md` | 研究构思：动机、核心发现、创新点 | Markdown |
| `outline.md` | 文章提纲：章节结构、各部分要点 | Markdown |
| `draft_v0.docx` | 初稿 | Word (.docx) |
| `draft_v1.docx` | 第一轮修改稿 | Word (.docx) |
| `style_samples/` | 你已发表的文章（风格样本） | PDF/Word |
| `sections/` | 分章节工作目录 | Markdown |

**concept.md 模板**：

```markdown
#论文构思

>目标期刊：[期刊名]
> 写作日期：[日期]

## 核心问题
（你研究的核心科学问题是什么？）

## 核心发现
（最重要的1-3 个发现是什么？）

## 创新点
（相比已有研究，你的贡献是什么？）

## 数据支撑
（有哪些实验数据支撑你的结论？）
```

**outline.md 模板**：

```markdown
# 论文提纲

> 目标期刊：[期刊名]
> 最后更新：[日期]

---

## 1. Introduction
### 1.1 背景知识
### 1.2 研究空白
### 1.3 本研究的目标与发现

## 2. Materials and Methods
（按实验类型分节）

## 3. Results
（按图表分节，每节对应一个 Figure）

## 4. Discussion
### 4.1 [主题1]
### 4.2 [主题2]
...
```

### 2.2 `notes/` — 笔记与分析

| 文件/目录 | 说明 |格式 |
|-----------|------|------|
| `style_guide.md` |风格提炼：从 style_samples 提炼用词、句式特点 | Markdown |
| `lit_summary.md` | 文献总览：作者/年份/核心发现 | Markdown |
| `knowledge/` | 知识积累：每次修改中学到的领域知识 | Markdown |
| `source_materials/` | 原文来源：文献原文摘录、图片截图 | Markdown/图片 |

### 2.3 `references/` — 参考文献库

三级分层，按需调用：

| 目录 | 数量 | 用途 |
|------|------|------|
| `01_core/` | 10-15 篇 | 引言和讨论的理论框架 |
| `02_important/` | 20-30 篇 | 方法对比、数据解释 |
| `03_supporting/` | 50-70 篇 | 按需查阅 |

---

## 三、操作流程详解

### 3.1 完整迭代循环

```
[你修改稿件 + 口头说明动机]
         ↓
   ┌─────┴─────┐
   ↓           ↓
记录知识    润色语言
(knowledge/)  (输出文字
              供你确认)
   ↓           ↓
   └─────┬─────┘
         ↓
   [你确认 / 讨论分歧]
         ↓
   [进入下一轮迭代]
```

### 3.2 每轮操作详细步骤

**步骤 1：你发来修改稿**
- 方式 A：把修改后的文字粘贴到对话中
- 方式 B：截图关键修改段落
- 方式 C：发 docx 文件

**步骤 2：你说明修改动机**
- 口头说明即可，不需要特殊格式
- 示例：
  > "我把保幼激素的定义提前了，因为读者需要先知道JH是什么，才能理解后面讲JH合成的重要性。文献支撑是 Liu et al. 2019, Insect Biochemistry, p.45"

**步骤 3：你提供文献原文**
- 方式 A：文字摘录
- 方式 B：截图
- 方式 C：提供 PDF

**步骤 4：AI 记录**
- 原文存入 `source_materials/01_text_excerpts/liu2019.md`
- 知识写入 `knowledge/2026-05-31-JH-definition-placement.md`
- 按风格润色修改后的文字

**步骤 5：你确认**
- 确认润色结果是否符合预期
- 有分歧时讨论，AI 调整

### 3.3 分章节推进

按以下顺序逐章节修改：

| 顺序 | 章节 | 修改重点 |
|------|------|---------|
| 1 | Introduction | 研究动机和空白，文献对话 |
| 2 | Materials & Methods | 准确性、可重复性 |
| 3 | Results | 逻辑呈现、图表描述准确性 |
| 4 | Discussion | 将发现嵌入知识体系，突出创新点 |
| 5 | Abstract | 精炼总结，与正文一致 |

---

## 四、文件格式处理

### 4.1 docx 输入处理流程

```
draft_v0.docx
     ↓
[用 mammoth 转 Markdown]
     ↓
draft_v0.md（传给 AI 处理）
     ↓
[修改后用 python-docx 导出]
     ↓
draft_v1.docx
```

**Python 转换脚本**（保存为 `tools/docx2md.py`）：

```python
import mammoth

# docx → markdown
with open("input.docx", "rb") as docx_file:
    result = mammoth.convert_to_markdown(docx_file)
    with open("output.md", "w", encoding="utf-8") as md_file:
        md_file.write(result.value)

print(f"Conversion complete. Warnings: {len(result.messages)}")
```

**markdown → docx**（保存为 `tools/md2docx.py`）：

```python
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()
# 读取 markdown 内容写入 docx
with open("input.md", "r", encoding="utf-8") as f:
    for line in f:
        doc.add_paragraph(line.strip())

doc.save("output.docx")
print("Export complete.")
```

### 4.2 表格和图片处理

- **表格**：保留 docx 中的表格结构，转换后表格用 Markdown 格式
- **图片**：docx 中嵌入的图片需要单独导出，AI 引用时标注图片路径
- **参考文献**：如果 docx 使用了文献管理软件（如 EndNote、Zotero）的引用字段，转换后需手动检查

---

## 五、知识积累模块详解

### 5.1 命名规范

`YYYY-MM-DD-<简短slug>.md`

示例：
- `2026-05-31-ca-specificity-meaning.md`
- `2026-05-31-methyl-donor-role-in-JH.md`

### 5.2 内容模板

```markdown
---
concept: 一句话概括
cited_refs: [Author2024, ...]
learned_from: 来自哪次讨论
date: YYYY-MM-DD
---

## 核心内容
（详细知识内容）

## 关联文献
- Author (Year): 关键发现

## 关联概念
- 相关知识条目文件名
```

### 5.3 调用方式

写新章节前，AI 会：
1. 搜索 `knowledge/` 目录关键词
2. 找到相关条目，读取引用
3. 在新章节中调用，或发现矛盾时更新条目

---

## 六、原文来源模块详解

### 6.1 目录结构

```
source_materials/
├── index.md               ← 总索引
├── 01_text_excerpts/      ← 文献文字摘录
├── 02_figures/            ← 文献图片截图
└── 03_papers/             ← PDF原文（可选）
```

### 6.2 摘录文件模板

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

## 我的理解（可选）
```

### 6.3 关联关系

```
knowledge条目
  └── cited_refs: [Author2024]
       ↓
  关联到 source_materials/01_text_excerpts/author2024.md
```

---

## 七、可移植性设计

### 7.1 框架与内容分离

| 部分 | 可移植性 |
|------|---------|
| 写作流程 | ✅ 完全通用 |
| 知识积累机制 | ✅ 完全通用 |
| 风格提炼方法 | ✅ 完全通用 |
| 目录结构规范 | ✅ 完全通用 |
| 具体领域知识 | ❌ 不可移植 |
| 参考文献库 | ❌ 不可移植 |
| 风格样本 | ❌ 不可移植 |

### 7.2 迁移到新项目

```bash
# 1. 复制模板
cp -r paper-writing-template/ my-new-project/

# 2. 删除自动生成的文件（保留空目录结构）
rm -rf my-new-project/notes/knowledge/*.md
rm -rf my-new-project/notes/source_materials/01_text_excerpts/*.md
rm -f my-new-project/manuscript/draft_v1.docx

# 3. 填入新内容
vim my-new-project/manuscript/concept.md
vim my-new-project/manuscript/outline.md
cp my-draft.docx my-new-project/manuscript/draft_v0.docx
cp my-papers/*.pdf my-new-project/manuscript/style_samples/

# 4. 开始工作
```

### 7.3 知识跨项目复用

如果新项目与旧项目领域相似：

```bash
# 复制旧项目的知识积累（手动筛选）
cp -r old-project/notes/knowledge/ new-project/notes/
cp -r old-project/notes/source_materials/ new-project/notes/

# 或只复制特定主题的知识
cp old-project/notes/knowledge/*methyl* new-project/notes/knowledge/
```

---

## 八、软件化路径

| 路径 | 难度 | 说明 |
|------|------|------|
| Claude Code 插件（当前） | 低 | 和现有工作流无缝集成 |
| 桌面客户端（Electron/Tauri） | 中 | 本地运行，数据自主 |
| 网页前端（React/Vue） | 高 | 多端同步，团队协作 |

---

## 九、版本历史

| 版本 | 日期 | 更新内容 |
|------|------|---------|
| v1.0 | 2026-05-31 | 初始版本，完成框架设计和目录结构 |