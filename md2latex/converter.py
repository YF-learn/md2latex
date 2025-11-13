import re
from .parser import parse_markdown

def inline_format(text):
    """处理行内格式：粗体、斜体、行内代码、链接"""
    text = re.sub(r"\*\*(.+?)\*\*", r"\\\\textbf{\1}", text)
    text = re.sub(r"\*(.+?)\*", r"\\\\emph{\1}", text)
    text = re.sub(r"`(.+?)`", r"\\\\texttt{\1}", text)
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r"\\\\href{\2}{\1}", text)
    return text

def convert_blocks_to_latex(blocks):
    tex = []
    for b in blocks:
        t = b["type"]

        if t == "heading":
            level = b["level"]
            if level == 1:
                tex.append(f"\\\\section*{{{inline_format(b['content'])}}}")
            elif level == 2:
                tex.append(f"\\\\subsection*{{{inline_format(b['content'])}}}")
            else:
                tex.append(f"\\\\subsubsection*{{{inline_format(b['content'])}}}")

        elif t == "paragraph":
            tex.append(inline_format(b["content"]) + "\n")

        elif t == "ul":
            tex.append("\\\\begin{itemize}")
            for item in b["items"]:
                tex.append("  \\\\item " + inline_format(item))
            tex.append("\\\\end{itemize}")

        elif t == "ol":
            tex.append("\\\\begin{enumerate}")
            for item in b["items"]:
                tex.append("  \\\\item " + inline_format(item))
            tex.append("\\\\end{enumerate}")

        elif t == "code":
            tex.append("\\\\begin{verbatim}")
            tex.append(b["content"])
            tex.append("\\\\end{verbatim}")

        elif t == "math":
            tex.append("\\\\begin{align}")
            tex.append(b["content"])
            tex.append("\\\\end{align}")

        elif t == "theorem":
            title = b.get("title", "")
            tex.append(f"\\\\begin{{theorem}}[{title}]")
            tex.append(b["content"])
            tex.append("\\\\end{theorem}")

        else:
            tex.append("% 未识别类型")

    return "\n\n".join(tex)

def get_template(doc_type):
    if doc_type == "beamer":
        path = "md2latex/templates/beamer.tex"
    else:
        path = "md2latex/templates/article.tex"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def convert_markdown_to_latex(md_text, doc_type="article"):
    blocks = parse_markdown(md_text)
    body = convert_blocks_to_latex(blocks)
    template = get_template(doc_type)
    return template.replace("%%BODY%%", body)
