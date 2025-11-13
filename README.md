# 🧩 md2latex —— Markdown 到 LaTeX 自动转换工具

## 📘 项目简介与功能说明

**md2latex** 是一个轻量级命令行工具，用于将 **Markdown 文本** 自动转换为 **LaTeX 文档**。  
它可输出学术论文（`article` 类）或演示幻灯片（`beamer` 类）格式，从而简化复杂 LaTeX 结构的编写过程。

本项目不依赖任何外部 Markdown 解析库，完全通过正则表达式与字符串处理实现。

### ✨ 核心功能

| 类别 | 功能描述 |
|------|-----------|
| **基础语法支持** | 支持标题、段落、列表、粗体、斜体、行内代码、超链接 |
| **数学公式支持** | 识别 `$$...$$` 数学块并自动转为 `align` 环境 |
| **定理环境支持** | 支持 `::: theorem 名称 :::` 语法，转换为 LaTeX 定理环境 |
| **代码块支持** | 将 ``` 代码块 ``` 转为 `verbatim` 环境 |
| **彩色文本框** | 模板中引入 `tcolorbox`，便于自定义 ColorBox 等环境 |
| **双文档类型** | 可输出 `article`（论文）或 `beamer`（幻灯片）两种格式 |

---

## ⚙️ 安装与运行指南

### 1️⃣ 环境要求
- Python ≥ 3.7  
- LaTeX 编译环境（推荐使用 `xelatex`）

### 2️⃣ 下载与结构
项目结构如下：

```
md2latex/
│-- README.md
│-- requirements.txt
│-- md2latex.py
│-- md2latex/
│   │-- __init__.py
│   │-- parser.py
│   │-- converter.py
│   └-- templates/
│       │-- article.tex
│       └-- beamer.tex
│-- examples/
│   │-- article_example.md
│   │-- beamer_example.md
│   └-- run_examples.sh
```

### 3️⃣ 安装方式
克隆或下载本仓库后，进入目录即可直接使用：

```bash
git clone https://github.com/YF-learn/md2latex.git
cd md2latex
```

无需安装依赖（项目不使用第三方库）。

---

## 🧭 命令行参数说明

执行主程序：

```bash
python md2latex.py <输入文件> -o <输出文件> [--type {article,beamer}]
```

### 参数说明

| 参数 | 说明 |
|------|------|
| `input` | 输入的 Markdown 文件路径 |
| `-o`, `--output` | 指定输出的 `.tex` 文件路径 |
| `--type` | 输出文档类型，可选 `article` 或 `beamer`（默认 `article`） |

### 示例
```bash
python md2latex.py examples/article_example.md -o output/article.tex --type article
python md2latex.py examples/beamer_example.md -o output/presentation.tex --type beamer
```

---

## 🧪 示例使用说明

示例文件位于 `examples/` 目录中，运行脚本：

```bash
bash run_examples.sh
```

执行后将生成：
- `examples/article_output.tex`
- `examples/beamer_output.tex`

可以使用 LaTeX 编译：
```bash
xelatex -shell-escape examples/article_output.tex
```

---

## 🧱 设计思路与技术选型说明

### 1️⃣ 设计目标
- 实现从 Markdown 到 LaTeX 的自动转换；
- 保持 Markdown 文档的结构层次；
- 支持至少 3 项 LaTeX 高级元素（定理环境、多行公式、代码块等）。

### 2️⃣ 技术选型
- **语言**：Python（轻量、适合文本处理）
- **解析方式**：基于正则表达式与行扫描算法（不依赖外部库）
- **模块划分**：
  - `parser.py`：将 Markdown 文本解析为结构化的 block 列表；
  - `converter.py`：将 block 转换为 LaTeX 语法；
  - `templates/`：存放 `article` 与 `beamer` 模板；
  - `md2latex.py`：主程序入口，提供命令行接口。

### 3️⃣ 功能实现逻辑
- **Markdown → Blocks**：解析标题（#）、列表（- 或数字）、数学块（$$）、代码块（```）、定理块（::: theorem）。
- **Blocks → LaTeX**：匹配类型后生成相应 LaTeX 环境语句。
- **模板替换**：将生成的内容插入模板文件中的 `%%BODY%%` 占位符。

### 4️⃣ 可扩展方向
- 支持表格（table）或图片插入；
- 支持自定义主题模板；
- 增加错误检测与日志输出。

---

## 📄 许可证
本项目仅用于课程学习与教学示例，遵守教育用途的开源精神。
