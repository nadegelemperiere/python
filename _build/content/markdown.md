---
slug: markdown
title: Markdown
section: Markup Languages
section_id: markup
order: 2
---

## Definition

Markdown is a lightweight way to turn plain text into clear, structured documents inside notebooks: titles, emphasis, lists, links, images, tables, quotes — and even formulas.

In short, it makes work readable, organized, and shareable.

When a notebook opens, text cells appear formatted (titles, bold, italic, …). Double-clicking a text cell reveals the raw Markdown text with its formatting symbols. While editing, the cell shows a live preview of how the formatted version will look.

Formatting symbols such as `**` or `#` directly affect how the text is displayed.

## Titles

- Start a line with `#` followed by a space → main title.
- Start a line with `##` followed by a space → subtitle.
- Start a line with `###` followed by a space → heading.

**Example.** After adding the following lines in a text cell, the formatted text shows a hierarchy of titles:

```markdown
# Climate Change Analysis
## 1. Temperature Trends
### 1.1 Data Sources
```

## Emphasis

- Surround text with `**…**` (no space) → **bold**.
- Surround text with `*…*` (no space) → *italic*.
- Surround text with `~~…~~` (no space) → ~~strikethrough~~.

```markdown
This is a **bold** text
This is an *italic* text
This is a ~~strikethrough~~ text
```

## Lists

- Start a line with `-` or `*` and a space → unordered list.
- Start a line with `1.`, `2.`, `3.`, … followed by a space → ordered list.

```markdown
1. Data Collection
2. Data Cleaning
   - Handle missing values
   - Remove duplicates
   - Normalize data
3. Data Analysis
   - Descriptive statistics
   - Correlation matrix
   - Visualization with matplotlib
4. Machine Learning
   - Train/test split
   - Model selection
   - Evaluation metrics
5. Communication of Results
```

## Images and links

A **URL** (Uniform Resource Locator) is a web address that indicates the exact location of a resource on the internet. Example: `http://www.fasny.org`.

A **hyperlink** is a clickable element — underlined text, a button, or an image — that directs the reader to another online resource defined by its URL.

To display an image in a notebook, the image must be publicly accessible on the internet (it must have a valid URL).

### Syntax

- A link is created with `[link text](link url)` (no space between `]` and `(`).
- An image is added with `![alternative text](image url)`.

```markdown
[Go To FASNY](https://www.fasny.org)
![FASNY logo](https://www.fasny.org/logo.png)
```

!!! warning "Common pitfall"
    The link or image will not display if there is a space between the square brackets and the parentheses.

## Tables

A table in Markdown is created using vertical bars (`|`) to separate columns and hyphens (`-`) to define the header row.

- The first line contains the column titles.
- The second line uses hyphens to separate the header from the data.
- The following lines contain the table's content.

```markdown
| Name   | Age | City         |
|--------|-----|--------------|
| Robert | 27  | New York     |
| Alan   | 21  | White Plains |
| George | 34  | Scarsdale    |
```

The colons (`:`) in the separator line define column alignment:

- Hyphens starting with `:` → left-aligned.
- Hyphens surrounded by `:` → centered.
- Hyphens ending with `:` → right-aligned.

!!! warning "Common pitfalls"
    The table will not display if rows have a different number of columns, or if there are empty lines between rows.

## Code

- Wrap inline code with single backticks: `` `code` ``.
- Use triple backticks at the start and end of a paragraph for a code block.
- Add a language name after the opening backticks to enable syntax coloring.

````markdown
Use `sum(values)` to total a list.

```python
def sum(values):
    result = 0
    for val in values:
        result += val
    return result
```
````

Formatted code in a text cell is **not executable** — it cannot be run like code in a code cell. Its purpose is illustration, not computation.

## Miscellaneous

- A line containing only `***` draws a separation line.
- Starting each line of a block with `>` creates a quoted block. A blank line starting with `>` separates two quoted paragraphs.

```markdown
> Markdown makes notebooks easier to read by mixing explanations with code.
>
> Tip: Quotes can include emphasis, lists, and code.
```
