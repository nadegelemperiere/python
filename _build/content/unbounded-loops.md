---
slug: unbounded-loops
title: Unbounded Loops
section: Python Lessons
section_id: python
order: 6
---

## Definition

In data science, you rarely know in advance how long a process should run. Data might be messy, models can converge unpredictably, and optimization routines can take 5 or 5,000 steps depending on the starting point.

That's where **unbounded loops** become indispensable.

An unbounded loop is a sequence of instructions that is repeated as long as a given condition is `True`.

## Blueprint

In Python, an unbounded loop is defined with the keyword `while`, followed by a Boolean expression and a colon `:`. Instructions to repeat must be **indented**.

```python
def unbound(t):
    while t < 100:
        t = t + 15
    return t

print(unbound(-33))
```

In `unbound`, the instruction `t = t + 15` is repeated as many times as needed, **as long as `t` is strictly less than 100**. The result is the first value of `t` that exceeds 100 after successive iterations.

## Important: avoid infinite loops

A `while` loop runs as long as the condition is true. If the condition never becomes false, the program never stops.

!!! warning "Make sure the condition can become False"
    Inside the loop, **at least one variable used in the condition must change** in a way that eventually makes the condition false.

```python
# BAD — infinite loop
t = 0
while t < 100:
    print("never ends!")
    # t never changes → loop runs forever

# GOOD — t increases each iteration
t = 0
while t < 100:
    t = t + 15
```

## When to use a `while` loop

Use `while` when **you don't know in advance** how many iterations are needed:

- Convergence of a numerical method (e.g. Newton's method, gradient descent).
- Searching for the first occurrence that satisfies a condition.
- Simulating until a system reaches a target state.

Use `for` when you know the exact number of iterations (see [Bounded Loops](/bounded-loops/)).
