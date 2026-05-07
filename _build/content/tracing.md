---
slug: tracing
title: Tracing a code
section: Methodology
section_id: methodology
order: 2
---

## What is tracing?

Tracing is the systematic process of following code execution **line by line**, manually tracking how variable values change at each step — without running the program.

!!! note "Why it matters"
    Tracing is one of the most powerful debugging and learning tools. It helps you understand what your code *actually* does (versus what you *think* it does), predict outcomes, and identify logical errors before they become bugs.

## When to use tracing

- **Learning new concepts** — understanding how loops, conditions, or functions work.
- **Debugging** — your code runs but produces unexpected results.
- **Code review** — understanding someone else's code or your own old code.
- **Before running** — predicting what a program will do.

## The tracing method — four steps

### 1. Create the trace table

Draw a table with these columns:

- **Step** — execution step number.
- **Line #** — the line being executed.
- **Instruction** — what is executed in human terms.
- **One column per variable** — each variable has its own column.

### 2. Execute line by line

- Skip comments and blank lines.
- For each line, determine what happens.
- Update the table after each change.

### 3. Update variable values

When a variable changes:

- Evaluate the right side of the assignment using *current* values.
- Write the new value in the variable's column.
- Use a dash `—` if a variable doesn't exist yet.

### 4. Track output

For `print` statements, write what gets printed in the **Output** column, using the current values of variables.

## Worked example — variable assignment

```python
x = 5
y = 10
x = x + y
y = x - 3
print(x, y)
```

| Step | Line | Instruction                             |  x  |  y  |
|:----:|:----:|-----------------------------------------|:---:|:---:|
| 1    |  1   | `x = 5`                                 |  5  |  —  |
| 2    |  2   | `y = 10`                                |  5  | 10  |
| 3    |  3   | `x = 5 + 10 = 15`                       | 15  | 10  |
| 4    |  4   | `y = 15 - 3 = 12`                       | 15  | 12  |
| 5    |  5   | `print(15, 12)` → displays `15 12`      | 15  | 12  |

!!! success "Key insight"
    On line 3 we use the **old** value of `x` (which is 5) to calculate the new value of `x` (which becomes 15). That is why `x = x + y` makes sense in programming — even though it's not a valid mathematical equation.

## Common tracing mistakes

!!! error "Using future values"
    Wrong: in `x = x + 5`, treating `x` as if it already had its new value when evaluating the right side.

    Correct: always use the *current* value of `x` to compute its new value.

!!! error "Confusing lines and steps"
    Wrong: assuming execution always starts at line 1.

    Correct: identify the actual entry point of the program. Function calls, in particular, jump back and forth in the code.

!!! error "Putting `0` for non-existent variables"
    Wrong: writing `0` in a column when the variable hasn't been created yet.

    Correct: leave the cell blank or write a dash `—`.

## Tips for success

- **Be systematic.** Don't skip lines or take mental shortcuts.
- **Show your work.** Write intermediate calculations.
- **Use clear symbols.** `—` for uninitialized variables.
- **Check your answer.** After tracing, run the code if you can — and compare.

!!! note "Mental model"
    Tracing is like being a human computer. Follow the instructions exactly as Python would, and you'll understand exactly what your code does.
