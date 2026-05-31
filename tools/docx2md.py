#!/usr/bin/env python3
"""
docx2md.py — 将 Word (.docx) 文档转换为 Markdown 格式
用法：python docx2md.py input.docx output.md
依赖：pip install mammoth
"""

import sys
import mammoth

def docx_to_markdown(input_path, output_path):
    with open(input_path, "rb") as docx_file:
        result = mammoth.convert_to_markdown(docx_file)
        markdown_content = result.value

    with open(output_path, "w", encoding="utf-8") as md_file:
        md_file.write(markdown_content)

    warnings = result.messages
    if warnings:
        print(f"转换完成，{len(warnings)} 个警告：")
        for w in warnings:
            print(f"  - {w.message}")
    else:
        print(f"转换完成：{input_path} → {output_path}")

    return len(warnings) == 0

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法：python docx2md.py input.docx output.md")
        sys.exit(1)
    docx_to_markdown(sys.argv[1], sys.argv[2])