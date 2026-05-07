---
slug: operators
title: Operators and types
section: Python Lessons
section_id: python
order: 1
---

## Python as a calculator

Python can do the same math as a calculator. The four basic operators are:

- `+` for addition
- `-` for subtraction
- `*` for multiplication
- `/` for division

```python
print(5 + 3)    # Addition
print(10 - 4)   # Subtraction
print(6 * 7)    # Multiplication
print(20 / 4)   # Division
```

**Example.** Calculate the price of 3 notebooks at €2.50 each, plus 2 pens at €1.20 each:

```python
print(3 * 2.50 + 2 * 1.20)
```

## Numeric types

Numbers in Python come in two types:

- `int` — whole numbers like `5`, `-10`, `0`.
- `float` — numbers with decimals like `3.14`, `-0.5`, `2.0`.

Check the type of a value with the built-in `type()` function:

```python
print(type(42))
print(type(3.14))
```

!!! warning "Division always returns a float"
    Even when dividing evenly, `/` returns a `float`:

    ```python
    print(10 / 2)        # 5.0  (not 5)
    print(type(10 / 2))  # <class 'float'>
    ```

## Power

`**` is the operator for exponentiation. It means *to the power of*:

- `2 ** 3` is 2³ = 2 × 2 × 2 = 8.
- `5 ** 2` is 5² = 5 × 5 = 25.

```python
print(2 ** 3)
print(5 ** 2)
print(10 ** 3)
print(7 ** 2)   # area of a square with side 7
```

!!! warning "Don't confuse with ^"
    In math you might see 2³ or 2^3, but in Python:

    - `2 ^ 3` does **not** compute the power.
    - `2 ** 3` is the correct operator.

## Operator precedence

When you use multiple operators, Python follows the same order as math class (PEMDAS):

1. Parentheses `( )`
2. Exponents `**`
3. Multiplication and division `*`, `/`, `//`, `%` (left to right)
4. Addition and subtraction `+`, `-` (left to right)

```python
print(2 + 3 * 4)     # 14   (multiplication first)
print((2 + 3) * 4)   # 20   (parentheses first)
```

## Special divisions

- `//` gives the **quotient** of an integer division.
- `%` gives the **remainder** of an integer division.

For `7 ÷ 2`:

- `7 // 2 = 3` (it fits 3 times)
- `7 % 2 = 1` (1 is left over)
- Check: `3 × 2 + 1 = 7` ✓

**Example.** When to use which:

```python
# 1 L of orange juice between 4 people (can be split)
print(1 / 4)        # 0.25 L each

# 7 sweets between 2 people (cannot be split)
print(7 // 2)       # 3 sweets each
print(7 % 2)        # 1 sweet left over

# Convert 137 minutes to hours and minutes
print(137 // 60)    # hours
print(137 % 60)     # minutes

# Test even / odd
print(10 % 2)       # 0 → even
print(11 % 2)       # 1 → odd
```

## Strings

A **string** is a data type that represents textual information. In Python, strings are written with quotation marks — either single (`'`) or double (`"`).

!!! note "Numbers vs. text"
    `5` is a number, but `"5"` is text!

    ```python
    print(type(5))       # int
    print(type("5"))     # str
    ```

Operators work differently on strings:

- `+` joins strings together.
- `*` repeats a string.

```python
print("Marie" + " " + "Curie")     # "Marie Curie"
print("=" * 20)                     # "===================="
```

!!! warning "Strings and numbers can't be mixed"
    `print("I am " + 15)` raises a `TypeError`. You must convert first — see the next section.

## Type conversion

Sometimes you need to change one type into another. Python gives you three functions:

- `str()` — converts to a string.
- `int()` — converts to an integer.
- `float()` — converts to a float.

```python
# Number to string (to combine with text)
print("I am " + str(15) + " years old")

# String to number (to calculate)
print((int("85") + int("92")) / 2)

# int ↔ float
print(float(5))     # 5.0
print(int(4.9))     # 4   (truncates, doesn't round!)
```

## Common mistakes

!!! error "Can't convert text that isn't a number"
    ```python
    int("Hello")    # ValueError
    ```

!!! error "Can't convert '3.14' directly to int"
    ```python
    int("3.14")              # ValueError
    int(float("3.14"))       # 3 — two steps work
    ```

!!! error "String math doesn't work like you'd expect"
    ```python
    print("10" + "5")              # "105" — joins text!
    print(int("10") + int("5"))    # 15  — convert first
    ```
