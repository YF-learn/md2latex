#!/usr/bin/env python3
import argparse
from md2latex.converter import convert_markdown_to_latex

def main():
    parser = argparse.ArgumentParser(description="Markdown → LaTeX 转换工具")
    parser.add_argument("input", help="输入的 Markdown 文件路径")
    parser.add_argument("-o", "--output", required=True, help="输出的 LaTeX 文件路径")
    parser.add_argument("--type", choices=["article", "beamer"], default="article", help="文档类型")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        md_text = f.read()

    tex_text = convert_markdown_to_latex(md_text, args.type)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(tex_text)

    print(f"✅ 转换完成: {args.input} → {args.output}")

if __name__ == "__main__":
    main()
