# LaTeX 幻灯片示例（Beamer 模式）

本示例展示如何从 Markdown 自动生成 **Beamer 幻灯片**。

---

## 幻灯片 1：项目概述

- 项目名称：**md2latex**
- 功能：Markdown → LaTeX 转换
- 支持格式：*article* 与 *beamer*

---

## 幻灯片 2：数学公式

### 行内公式
爱因斯坦质能方程：$E = mc^2$

### 多行公式
$$
F = ma \\
E = hf
$$

---

## 幻灯片 3：代码块

```python
for i in range(3):
    print("Slide", i)
```

---

## 幻灯片 4：定理环境

::: theorem 算术基本定理
每个大于 1 的整数要么是素数，要么可以唯一分解为素数的乘积。
:::

---

## 幻灯片 5：结语

- 轻量级实现，无需第三方库  
- 保持 Markdown 文档结构与层次  
- 支持 LaTeX 高级环境  
- 输出可直接编译的 `.tex` 文件
