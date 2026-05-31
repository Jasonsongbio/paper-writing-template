# 人机协作学术论文写作模板 / Paper Writing Template

> 5 分钟上手指南
> 版本：v1.0
> 适用场景：任何学科的研究论文写作

---

## 这个模板是什么

一套**人机协作的学术论文迭代写作流程**，核心特点：

- AI 生成初稿 → 人类专家修改 →逐处讨论动机和文献 → AI积累领域知识 → 润色语言 → 循环迭代
- AI 在每一轮修改中学习，最终能独立产出高质量稿件
- **像培养博士生一样培养 AI**

---

## 快速开始（5 分钟）

### Step 1：复制模板

```bash
git clone https://github.com/YOUR_USERNAME/paper-writing-template.git
cd paper-writing-template
```

### Step 2：填入你的内容

| 文件 | 说明 | 必须？ |
|------|------|--------|
| `manuscript/concept.md` |你的研究构思（动机、核心发现、创新点） | 是 |
| `manuscript/outline.md` | 文章提纲（章节结构、各部分要点） | 是 |
| `manuscript/draft_v0.docx` | 你的初稿（Word 格式） | 是 |
| `manuscript/style_samples/` | 你已发表的文章（1-3 篇 PDF/Word） | 推荐 |
| `references/` | 你的文献库（按重要程度分三层） | 推荐 |

### Step 3：在 Claude Code 中开始

```bash
# 进入你的项目目录
cd /path/to/your/project

# 开始工作——告诉 AI：
"这是我正在写的论文，项目路径是 XXX，
请按照 collab-writing-framework 的流程帮我工作"
```

### Step 4：核心工作循环

1. AI 生成/修改章节初稿
2. 你在 Word 中修改，并在对话中说明每处修改的原因
3. 你提供修改处引用的文献原文/截图
4. AI 记录知识 + 润色语言
5. 你确认，进入下一章节

---

## 目录结构

```
paper-writing-template/
├── README.md
├── TEMPLATE.md              ← 完整模板说明（本文档）
├── docs/plans/
│   └── collab-writing-framework.md  ← 框架设计文档
├── manuscript/
│   ├── concept.md            ← [填] 研究构思
│   ├── outline.md            ← [填] 文章提纲
│   ├── draft_v0.docx        ← [填] 初稿
│   ├── draft_v1.docx ← [自动] 第一轮修改稿
│   ├── style_samples/        ← [填] 风格样本（你已发表的文章）
│   └── sections/ ← [自动] 分章节输出
├── notes/
│   ├── style_guide.md        ← [自动] 风格提炼
│   ├── lit_summary.md        ← [自动] 文献总览
│   ├── knowledge/           ← [自动] 知识积累
│   │   └── README.md
│   └── source_materials/     ← [自动] 原文来源
│       ├── index.md
│       ├── 01_text_excerpts/
│       ├── 02_figures/
│       └── 03_papers/
└── references/
    ├── 01_core/             ← [填] 核心文献10-15 篇
    ├── 02_important/         ← [填] 重要文献 20-30 篇
    └── 03_supporting/       ← [填] 支撑文献 50-70 篇
```

`[填]` = 你需要提供的文件 `[自动]` = AI 在工作中自动生成

---

## 支持的文件格式

| 操作 | 支持格式 |
|------|---------|
| 论文初稿输入 | Word (.docx)、Markdown (.md)、纯文本 |
| 论文输出 | Word (.docx)、Markdown (.md)、LaTeX |
| 文献 | PDF、Word (.docx) |
| 笔记 | Markdown (.md) |

**docx 转换工具**：
- 读入 docx：`mammoth`（Python）或在线工具
- 导出 docx：`python-docx`（Python）
- 跨格式转换：`pandoc`（推荐安装）

---

## 框架核心原则

1. **人类始终掌控方向** — 每处修改由你主导
2. **原文是锚点** — 每条知识必须有文献原文支撑
3. **自然工作流** — 不增加额外负担，像平常改稿一样说话即可
4. **渐进升级** — 先跑通，再优化，不追求一步到位
5. **你拥有数据** — 所有文件均可直接读写，不依赖任何黑盒工具

---

## 常见问题

**Q：AI 会不会编文献？**
A：框架要求每条知识必须附原文出处。AI 引用时会标注 `[需要核实]`，由你确认后消除标记。

**Q：docx 怎么和 AI 配合？**
A：你把 docx 内容粘贴到对话中，或截图关键段落，AI 同样可以处理。也可以用 mammoth 转成 Markdown 后传给 AI。

**Q：一个人也能用吗？**
A：完全可以。事实上"自我审稿"模式（自己改稿、自己说明动机）也有价值，框架会自动记录你的审稿逻辑。

---

## 相关资源

-框架设计文档：`docs/plans/collab-writing-framework.md`
- 知识积累模块说明：`notes/knowledge/README.md`
- 原文来源模块说明：`notes/source_materials/index.md`