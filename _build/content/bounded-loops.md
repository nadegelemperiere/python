---
slug: bounded-loops
title: Bounded Loops
section: Python Lessons
section_id: python
order: 5
---

## Definition

A **bounded loop** repeats a block of instructions a fixed number of times.

This type of loop is essential in data science when you know in advance how many iterations are needed — for example, when processing each row of a dataset, simulating a fixed number of samples, or training a model for a set number of epochs.

## Blueprint

In Python, a bounded loop is defined with the keyword `for`, followed by a variable name (the **loop variable**), the keyword `in`, and the sequence to iterate over. The line ends with a colon `:`. Instructions to repeat must be **indented**.

```python
def bound(x):
    for num in range(10):
        x = x + 5
    return x

print(bound(4))
```

In `bound`, the instruction `x = x + 5` on line 3 is repeated 10 times. The loop variable `num` takes the successive values `0, 1, 2, …, 9` — that is, 10 values in total.

The result is the input value `4`, to which `5` is added 10 times: `4 + 10 × 5 = 54`.

## Why bounded loops matter

A bounded loop lets Python handle repetition automatically. It prevents you from rewriting the same instruction many times — which would be tedious, error-prone, and sometimes impossible when the number of repetitions grows large.

### Without a loop

```python
balance = 1000
rate = 0.02
payment = 50

# Month 1
balance = balance * (1 + rate) - payment
# Month 2
balance = balance * (1 + rate) - payment
# ... (repeated 12 times)

print("Remaining balance after 1 year:", balance)
```

This works, but the same logic is repeated 12 times. To simulate 24 months, you would have to add 12 more lines.

### With a bounded loop

```python
def left_to_pay(initial_amount, rate, payment, months_passed):
    balance = initial_amount
    for month in range(months_passed):
        balance = balance * (1 + rate) - payment
    return balance

print("Remaining balance after 1 year:",
      left_to_pay(1000, 0.02, 50, 12))
print("Remaining balance after 2 years:",
      left_to_pay(1000, 0.02, 50, 24))
```

## The `range` function

`range()` generates a sequence of integers used in bounded loops:

- `range(n)` — integers from `0` (included) to `n` (excluded).
- `range(a, b)` — integers from `a` (included) to `b` (excluded).
- `range(a, b, p)` — integers from `a` (included) to `b` (excluded) with step `p` (which may be negative).

```python
for i in range(5):
    print(i)            # 0, 1, 2, 3, 4

for j in range(3, 6):
    print(j)            # 3, 4, 5

for k in range(8, -2, -3):
    print(k)            # 8, 5, 2, -1
```

## Loop variable and accumulators

The **loop variable** changes value at each iteration — it can represent time steps, trials, or indices.

An **accumulator** is a variable initialized before the loop that stores a running total or progressive result.

```python
def sum_first_integers(n):
    total = 0
    for i in range(n + 1):
        total = total + i
    return total

print(sum_first_integers(6))     # 21
print(sum_first_integers(100))   # 5050
```

In this example, `total` is the accumulator and `i` is the loop variable.
