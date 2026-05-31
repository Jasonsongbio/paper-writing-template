#!/usr/bin/env python3
"""
md2docx.py — 将 Markdown 文档转换为 Word (.docx) 格式
用法：python md2docx.py input.md output.docx
依赖：pip install python-docx

注意：此脚本做基础转换（段落、标题、加粗、斜体、列表）。
复杂的 LaTeX 公式、表格、图片等需要额外处理。
如需完整转换，推荐使用 pandoc：pandoc input.md -o output.docx
"""

import sys
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def md_to_docx(input_path, output_path):
    doc = Document()

    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()

        # 跳过空行
        if not line:
            doc.add_paragraph()
            i += 1
            continue

        # 标题
        m = re.match(r'^(#{1,6})\s+(.*)', line)
        if m:
            level = len(m.group(1))
            text = m.group(2)
            p = doc.add_heading(text, level=level)
            i += 1
            continue

        # 引用块
        if line.startswith(">"):
            text = line.lstrip("> ").strip()
            p = doc.add_paragraph()
            run = p.add_run(text)
            run.italic = True
            p.paragraph_format.left_indent = Inches(0.5)
            i += 1
            continue

        # 列表项
        m = re.match(r'^[-*+]\s+(.*)', line)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            _add_formatted_text(p, m.group(1), lines, i)
            i += 1
            continue

        # 编号列表
        m = re.match(r'^\d+\.\s+(.*)', line)
        if m:
            p = doc.add_paragraph(style="List Number")
            _add_formatted_text(p, m.group(1), lines, i)
            i += 1
            continue

        # 普通段落
        p = doc.add_paragraph()
        _add_formatted_text(p, line, lines, i)
        i += 1

    doc.save(output_path)
    print(f"导出完成：{input_path} → {output_path}")


def _add_formatted_text(paragraph, text, lines, idx):
    """处理行内格式（加粗、斜体）并添加到段落"""
    # 移除 markdown 格式标记，保留文字
    # 加粗：**text** 或 __text__
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'__(.+?)__', r'\1', text)
    # 斜体：*text* 或 _text_
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    text = re.sub(r'_(.+?)_', r'\1', text)
    paragraph.add_run(text)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法：python md2docx.py input.md output.docx")
        sys.exit(1)
    md_to_docx(sys.argv[1], sys.argv[2])