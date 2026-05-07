---
slug: conditionals
title: Booleans and Conditionals
section: Python Lessons
section_id: python
order: 4
---

## What is a condition?

A condition is a Boolean expression that controls whether a block of code is executed or not. A condition is characterized by three components:

- A **Boolean expression** — evaluates to `True` or `False`.
- One or more **code blocks** — the executable instructions.
- A **selection rule** — determines which block runs.

```python
x = 5
if x > 0:
    print("x is positive")
```

## Why conditions matter

Without conditionals, a function can only apply a formula — it always executes the same instructions, regardless of input.

```python
def square(x):
    return x ** 2

print(square(5))    # 25
print(square(-3))   # 9
print(square(0))    # 0
```

This function always does the same thing: multiply the input by itself. It's a **formula**.

Some calculations are not formulas — they are **rules**. A rule requires choosing different operations based on the input.

The absolute value `|x|` cannot be computed with a single formula:

```python
def absolute_value(x):
    if x < 0:
        return -x
    else:
        return x

print(absolute_value(-7))   # 7
print(absolute_value(3))    # 3
print(absolute_value(0))    # 0
```

Estimating shipping cost is also a rule:

```python
def shipping_cost(weight):
    if weight <= 1:
        return 5
    elif weight <= 5:
        return 10
    else:
        return 15
```

## Anatomy of a conditional

```python
if condition1:
    # Instructions (must be indented)
    result = 1
elif condition2:
    # Instructions (must be indented)
    result = 2
else:
    # Instructions (must be indented)
    result = 3
```

**Syntactic components:**

- `if` — starts the conditional structure.
- A Boolean expression that evaluates to `True` or `False`.
- A colon `:` marks the end of the condition.
- The indented block contains instructions executed when the condition is `True`.
- `elif` (optional) — adds alternative conditions, tested sequentially.
- `else` (optional) — runs when all previous conditions are `False`.

```python
# Minimal: if only
if x > 0:
    print("positive")

# if/else
if x > 0:
    print("positive")
else:
    print("not positive")

# if/elif/elif/else
if x > 0:
    print("positive")
elif x < 0:
    print("negative")
elif x == 0:
    print("zero")
else:
    print("not a number")
```

## Boolean expressions

A Boolean expression evaluates to `True` or `False`. They are the building blocks of conditions — they answer yes/no questions about data.

```python
score = 85
temperature = 30
age = 16

print(score >= 80)      # True
print(temperature < 0)  # False
print(age == 18)        # False
print(score > 70)       # True
```

### Comparison operators

| Operator | Meaning           | Example   | Result |
|:--------:|-------------------|-----------|:------:|
| `==`     | equal to          | `5 == 5`  | True   |
| `!=`     | not equal to      | `5 != 3`  | True   |
| `<`      | less than         | `3 < 8`   | True   |
| `>`      | greater than      | `10 > 12` | False  |
| `<=`     | less or equal     | `7 <= 7`  | True   |
| `>=`     | greater or equal  | `9 >= 4`  | True   |

!!! warning "= vs. =="
    - `=` assigns a value to a variable.
    - `==` compares two values.

    ```python
    a = 10
    print(a)         # 10
    print(a == 10)   # True
    ```

## Boolean operators

Boolean operators combine or modify Boolean expressions. Python has three: `and`, `or`, `not`.

### `and`

`A and B` is `True` only if both `A` and `B` are `True`:

```python
x = 12
condition = (x > 10) and (x % 2 == 0)
print(condition)        # True
```

### `or`

`A or B` is `True` if at least one of them is `True`:

```python
x = 7
condition = (x < 0) or (x > 5)
print(condition)        # True
```

### `not`

`not A` reverses the Boolean value of `A`:

```python
x = 0
condition = not (x > 0)
print(condition)        # True
```

### Combining Boolean operators

```python
score = 75
if score >= 50 and score < 80:
    grade = "pass"
else:
    grade = "other"
print(grade)            # "pass"
```

### Operator precedence

When several Boolean operators appear in the same expression, Python applies them in this order:

1. `not`
2. `and`
3. `or`

Use parentheses to remove ambiguity and improve readability.

```python
a, b, c = 5, 10, 5
result = (a == b) or (a == c and b > 0)
print(result)           # True
```

## Tracing a conditional

Tracing requires identifying which conditions are evaluated, their Boolean result, and which block is executed.

```python
score = 72

if score >= 80:
    result = "A"
elif score >= 60:
    result = "B"
else:
    result = "C"

print(result)
```

| Step | Line | Instruction              | score | result |
|:----:|:----:|--------------------------|:-----:|:------:|
| 1    | 1    | `score = 72`             | 72    | —      |
| 2    | 2    | `72 >= 80` → False       | 72    | —      |
| 3    | 4    | `72 >= 60` → True        | 72    | —      |
| 4    | 5    | `result = "B"`           | 72    | B      |

**Key observations:** conditions are tested sequentially, only one branch executes, all other branches are skipped.

## Common errors

!!! error "Assignment (`=`) instead of comparison (`==`)"
    ```python
    if x = 10:        # SyntaxError
        ...

    if x == 10:       # OK
        ...
    ```

!!! error "Missing colon"
    The colon `:` is mandatory after `if`, `elif`, and `else`.

!!! error "Incorrect indentation"
    Code inside an `if` block must be indented (4 spaces standard). Without indentation, Python raises `IndentationError`.

!!! error "elif after else"
    `else` must always be the **last** clause. Once you use `else`, you cannot add more conditions with `elif`.

!!! error "Broad before specific (dead code)"
    ```python
    def classify(score):
        if score >= 60:        # Too broad — catches everything ≥ 60
            return "Pass"
        elif score >= 80:      # DEAD CODE — never reached
            return "Good"
        elif score >= 90:      # DEAD CODE — never reached
            return "Excellent"

    classify(95)               # "Pass" — wrong!
    ```

    Order conditions from **most restrictive** to **least restrictive**:

    ```python
    def classify(score):
        if score >= 90:
            return "Excellent"
        elif score >= 80:
            return "Good"
        elif score >= 60:
            return "Pass"
        else:
            return "Fail"
    ```

!!! error "Using if instead of elif (non-exclusive conditions)"
    ```python
    def get_grade(score):
        grade = "F"
        if score >= 90:
            grade = "A"
        if score >= 80:        # checked anyway!
            grade = "B"
        if score >= 70:
            grade = "C"
        if score >= 60:
            grade = "D"
        return grade

    get_grade(95)              # "D" — wrong!
    ```

    Use `elif` when conditions are mutually exclusive — only one should execute.

    ```python
    def get_grade(score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    ```
