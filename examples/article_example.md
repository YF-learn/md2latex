# 这是一个 Markdown 转 LaTeX 的示例文档

本项目展示了从 **Markdown** 到 **LaTeX (article)** 的自动转换功能。  
你可以使用 *简单的 Markdown 语法* 生成结构化的学术文档。

---

## 一、Markdown 基本语法

### 1.1 列表与强调
- 支持无序列表
- 支持 **粗体** 与 *斜体*
- 支持 [超链接](https://www.latex-project.org)
- 支持行内代码 `print("Hello, world!")`

### 1.2 有序列表
1. 第一项
2. 第二项
3. 第三项

---

## 二、数学公式环境

### 2.1 行内公式
物理学中著名的能量公式为 $E = mc^2$。

### 2.2 多行数学公式
$$
E = mc^2 \\
F = ma
$$

---

## 三、定理环境示例

::: theorem 勾股定理
设直角三角形两直角边长为 $a,b$，斜边长为 $c$，则满足关系：
$$
a^2 + b^2 = c^2
$$
:::

---

## 四、代码块

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(6)
```

---

## 五、彩色文本框（ColorBox 示例）

> 以下内容将在模板中显示为彩色框：

```text
::: colorbox
LaTeX 可以通过 tcolorbox 包实现美观的彩色文本框。
:::
```

---

## 六、结论

本文展示了 Markdown 转换为 LaTeX 的基础能力与高级元素支持。  
通过本工具，可以快速生成格式规范的 **学术论文** 或 **技术报告**。
