---
slug: latex
title: LaTeX
section: Markup Languages
section_id: markup
order: 3
---

## Definition

LaTeX is a markup language used to write mathematical formulas. In a notebook, it can be written inside text cells using special symbols.

- To add an **inline formula** — a formula in the middle of a regular sentence — wrap the LaTeX code in single dollar signs (`$ … $`).
- To add a **formula block** — a paragraph dedicated to a formula — use double dollar signs (`$$ … $$`) at the beginning and at the end.

## Examples

The mean value of a dataset:

```latex
$$\text{mean} = \frac{1}{n} \sum_{i=1}^{n} x_i$$
```

The variance of a dataset:

```latex
$$\text{var} = \frac{1}{n} \sum_{i=1}^{n} \left( x_i - \text{mean} \right)^2$$
```

When rendered, the formula appears as a typeset mathematical expression instead of raw text.

## Online LaTeX editors

Online tools such as the [Online LaTeX Equation Editor](https://www.codecogs.com/latex/eqneditor.php) provide a Google-Docs-style UI to build formulas visually and show the generated LaTeX code.

!!! note "How to copy a formula"
    Copy the **LaTeX code** (not the rendered image) and paste it into a notebook text cell between dollar signs.
