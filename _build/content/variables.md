---
slug: variables
title: Variables and Assignment
section: Python Lessons
section_id: python
order: 2
---

## What is a variable?

In computer science, a variable is a memory space that has a **name** and stores a **value**. It can only hold one value at a time, and that value can change while the program runs. A variable is created using the assignment operator `=`.

!!! note "Analogy"
    A variable is like a labeled box:

    - The **name** is the label and lets you find it later.
    - The **value** is its content. It can be changed.

```python
age = 15
print(age)
```

**Execution sequence:**

1. Python creates a storage location named `age`.
2. The value `15` is stored in this location.
3. `print()` retrieves and displays the value: `15`.

!!! warning "= is not equality"
    The assignment operator `=` does **not** denote mathematical equality. It is an instruction to store a value in a variable.

## The problem variables solve

Consider a practical scenario: calculating engagement scores for social-media posts. The platform uses this formula:

`engagement = likes × 1.0 + comments × 3.0 + shares × 5.0`

| User           | Likes | Comments | Shares |
|----------------|------:|---------:|-------:|
| @TechReviewer  | 1,240 |       89 |     34 |
| @FoodBlogger   | 2,350 |      156 |     67 |

### Approach 1 — without variables

```python
print((1240 * 1.0) + (89 * 3.0) + (34 * 5.0))
print((2350 * 1.0) + (156 * 3.0) + (67 * 5.0))
```

**Problem.** If the platform decides shares should now count `7.0` instead of `5.0`, you must find and replace `5.0` in every calculation. With 50 users analyzed daily, that's 50 places to update — and if you miss one, results are inconsistent.

### Approach 2 — with variables

```python
# Define the logic once
like_weight = 1.0
comment_weight = 3.0
share_weight = 5.0

# Apply to different users
tech_score = (1240 * like_weight) + (89 * comment_weight) + (34 * share_weight)
food_score = (2350 * like_weight) + (156 * comment_weight) + (67 * share_weight)

print(tech_score, food_score)
```

**Advantages:**

- Single source of truth: the model is defined once, at the top.
- Instant updates: change one line and all calculations reflect it.
- No inconsistencies: impossible to use old weights anywhere.
- Clear intent: `share_weight` is more meaningful than `5.0`.

!!! success "Key principle"
    Variables enable the **define-once, use-everywhere** paradigm — fundamental to efficient data analysis and a major source of bug-prevention.

## Variable reassignment

A variable's value can be changed through reassignment. The statement `variable = variable + 5` follows this execution sequence:

1. Evaluate the right side: retrieve the current value of `variable`, add `5`.
2. Store the computed result back into `variable`.
3. The previous value is permanently replaced.

**Example — bank account.** Initial balance €1,000, deposit €500, then withdrawal €200:

```python
balance_in_dollars = 1000
balance_in_dollars = balance_in_dollars + 500
balance_in_dollars = balance_in_dollars - 200
print(balance_in_dollars)
```

## Variable types

Python determines a variable's type based on the value assigned to it.

```python
student_name = "Alan"   # str
age = 15                # int
height = 1.65           # float

print(student_name, age, height)
print(type(student_name), type(age), type(height))
```

The `type()` function reveals that Python has automatically assigned the appropriate type to each variable based on its value.

## Naming convention

**Rules (enforced by Python):**

- Names must begin with a letter or underscore (not a digit).
- Names may contain only letters, digits, and underscores.
- Names are case-sensitive: `age` and `Age` are different variables.
- Reserved keywords (`print`, `if`, `for`, …) cannot be used as variable names.

**Style (recommended for readability):**

- Use lowercase letters with underscores between words: `student_age`.
- Choose descriptive names that include units when relevant: `price_in_dollars` instead of `x`.
- Avoid ambiguous abbreviations. Be consistent.

### Poor vs. effective naming

```python
# Poor — unclear, non-descriptive
x = "Alan"
s = 85
n = 1.65

# Effective — clear and self-documenting
student_name = "Alan"
test_score = 85
height_meters = 1.65
```

The second approach requires no comments to understand each variable's purpose — the principle of **self-documenting code**.

## Tracing code

**Tracing** is the process of following program execution line by line, manually tracking the value of each variable at each step without actually running the code.

This technique is essential to:

- Understand complex logic.
- Predict program output before execution.
- Identify logical errors (bugs).
- Verify the code performs as intended.

### Methodology

1. Construct a table with one column for each variable.
2. Examine each line sequentially from top to bottom.
3. For every assignment statement:
    1. Evaluate the right side using current variable values.
    2. Update the appropriate column with the new value.
4. Continue until all lines are processed.

**Practice — trace this before running:**

```python
x = 10
y = 5
x = x + y
y = x - 3
print(x, y)
```

## Common mistakes

!!! error "Using before defining"
    ```python
    print(score)
    score = 100
    ```
    **Fix:** create a variable before you use it.

!!! error "Case sensitivity"
    ```python
    Age = 15
    age = age + 1   # NameError: name 'age' is not defined
    ```
    `Age` and `age` are different. Use lowercase consistently.

!!! error "Typos"
    ```python
    student_name = "Alan"
    print(studnet_name)   # NameError
    ```
    Check spelling carefully.
