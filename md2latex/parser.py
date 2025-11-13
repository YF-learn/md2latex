import re

def parse_markdown(md_text):
    """
    简易 Markdown 解析器：
    识别 block 级元素：标题、列表、代码块、数学块、定理块、段落
    返回列表，每个元素是 dict: {"type": ..., "content": ...}
    """
    lines = md_text.splitlines()
    blocks = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # 空行
        if line.strip() == "":
            i += 1
            continue

        # 标题
        if line.startswith("#"):
            level = len(line.split(" ")[0])
            text = line[level:].strip()
            blocks.append({"type": "heading", "level": level, "content": text})
            i += 1
            continue

        # 无序列表
        if re.match(r"^[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i]):
                items.append(lines[i][2:].strip())
                i += 1
            blocks.append({"type": "ul", "items": items})
            continue

        # 有序列表
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i]).strip())
                i += 1
            blocks.append({"type": "ol", "items": items})
            continue

        # 代码块
        if line.startswith("```"):
            lang = line.strip()[3:]
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "code", "lang": lang, "content": "\n".join(code_lines)})
            continue

        # 数学块 ```math
        if line.strip().startswith("$$"):
            math_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("$$"):
                math_lines.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "math", "content": "\n".join(math_lines)})
            continue

        # 定理块 ::: theorem
        if line.strip().startswith("::: theorem"):
            title = line.replace("::: theorem", "").strip()
            i += 1
            body = []
            while i < len(lines) and not lines[i].strip().startswith(":::"):
                body.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "theorem", "title": title, "content": "\n".join(body)})
            continue

        # 普通段落
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() != "":
            paragraph.append(lines[i])
            i += 1
        blocks.append({"type": "paragraph", "content": "\n".join(paragraph)})

    return blocks
