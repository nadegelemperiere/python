---
slug: functions
title: Functions
section: Python Lessons
section_id: python
order: 3
---

## What is a function?

A function is a reusable block of code characterized by four components:

| Component       | Cardinality | Required? |
|-----------------|:-----------:|:---------:|
| Name            | exactly 1   | yes       |
| Parameters      | 0 to ∞      | optional  |
| Instructions    | at least 1  | yes       |
| Return values   | 0 to ∞      | optional  |

!!! note "Analogy"
    A function is like a recipe:

    - The recipe has a **name**.
    - It needs **ingredients**: these are the parameters.
    - You follow the **steps**: these are the instructions.
    - You get a **meal** at the end: this is what's returned.

    Once you have the recipe, you can make cookies any time — just give it the ingredients!

### Simple example

```python
def compute_mean(value1, value2):
    result = (value1 + value2) / 2
    return result

mean = compute_mean(2, 4)
print(mean)
```

- `def compute_mean(value1, value2):` defines a function named `compute_mean` with two parameters.
- `result = (value1 + value2) / 2` is the instruction step that computes the average and stores it in a variable named `result`.
- `return result` is the final instruction step which specifies the output value.
- `compute_mean(2, 4)` executes the function with specific values.
- The returned value is stored in the variable `mean`.

## Why functions matter

Imagine a program that calculates rectangular areas for several rooms.

### Approach 1 — repetitive code

```python
# Living room area
length1 = 5
width1 = 4
area1 = length1 * width1

# Bedroom area
length2 = 3.5
width2 = 3
area2 = length2 * width2

# Kitchen area
length3 = 4
width3 = 3.5
area3 = length3 * width3

print(area1, area2, area3)
```

**Problems:**

- The calculation `length * width` appears three times.
- Six variables track three calculations.
- Each repetition introduces potential transcription errors.
- Modifying the formula requires updating multiple locations.
- Code readability deteriorates as repetitions increase.

### Approach 2 — function-based code

```python
def calculate_area(length, width):
    area = length * width
    return area

area1 = calculate_area(5, 4)
area2 = calculate_area(3.5, 3)
area3 = calculate_area(4, 3.5)

print(area1, area2, area3)
```

**Advantages:**

- The formula exists in a single location.
- Code length is reduced.
- Transcription errors are eliminated.
- Formula modifications require updating only one location.
- Code intent is immediately clear.
- The function can be reused throughout the program.

!!! success "DRY — Don't Repeat Yourself"
    When identical or similar code appears multiple times, a function should be created to encapsulate that logic. **Rule of thumb:** if code is copied and pasted, it should be converted into a function.

## Anatomy of a function

```python
def function_name(parameter1, parameter2):
    # Instructions (must be indented by 4 spaces)
    result = parameter1 + parameter2
    return result
```

**Syntactic components:**

- `def` — keyword starting a function definition.
- `function_name` — identifier (use descriptive names).
- `(parameter1, parameter2)` — parameter list (may be empty).
- `:` — colon concluding the function header.
- **Indentation** — every statement of the function body must be indented (4 spaces).
- `return` — transmits the output value(s) and immediately ends the function.

### Example 1 — zero parameters, one return value

```python
def get_pi():
    return 3.14159

pi_value = get_pi()
print("π ≈", pi_value)
```

Even without parameters, parentheses `()` are mandatory.

### Example 2 — one parameter, one return value

```python
def square(x):
    result = x ** 2
    return result

number = 7
squared = square(number)
print(f"{number}² = {squared}")
```

### Example 3 — multiple parameters, one return value

```python
def calculate_rectangle_area(length, width):
    area = length * width
    return area

room1_area = calculate_rectangle_area(5, 3)
room2_area = calculate_rectangle_area(10, 4)

print("Room 1 area:", room1_area, "square units")
print("Room 2 area:", room2_area, "square units")
```

### Example 4 — multiple parameters, multiple return values

```python
def divide_with_remainder(dividend, divisor):
    quotient = dividend // divisor
    remainder = dividend % divisor
    return quotient, remainder

q, r = divide_with_remainder(17, 5)
print(f"17 ÷ 5 = {q} remainder {r}")
```

Multiple return values are implemented as **tuples**. The statement `return quotient, remainder` creates the tuple `(quotient, remainder)`, which is unpacked upon assignment.

## Naming convention

**Effective names:**

- `calculate_average()` — describes the operation.
- `convert_celsius_to_fahrenheit()` — clear purpose.

**Ineffective names:**

- `function1()` — no semantic meaning.
- `do_stuff()` — vague purpose.

Use lowercase with underscores separating words (snake_case).

## Functions communicate through return values

!!! warning "Functions should RETURN, not PRINT"
    When you write a function, you create a tool that other parts of your program will use. Functions must give back results so they can be stored, used in calculations, passed to other functions, tested, and verified.

**Bad — using `print` inside a function:**

```python
def calculate_area(length, width):
    area = length * width
    print(area)            # NEVER do this!

result = calculate_area(5, 3)   # prints 15 but...
print(result)                    # None — the function gave nothing back
double = result * 2              # ERROR — can't multiply None by an int
```

**Good — using `return`:**

```python
def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(5, 3)   # nothing prints — value stored
print(result)                    # we choose when to display: 15
double = result * 2              # works perfectly: 30
```

**The rule:**

- `return` = the function's output, for the program to use.
- `print()` = displaying information to humans, for viewing only.

In this course, functions should never contain `print` statements — except temporarily while debugging.

## Calling functions

**Definition vs. invocation:**

- **Definition** (using `def`): creates the function but does not execute it.
- **Invocation** (using the function name with parentheses): executes the function's instructions.

!!! note "Analogy"
    - Definition = Writing a recipe in a cookbook.
    - Invocation = Actually preparing the meal.

```python
# DEFINITION — creates the function (nothing executed yet)
def calculate_double(x):
    return x * 2

# INVOCATION — executes it
result = calculate_double(5)
print("Result:", result)
```

## Functions calling other functions

Functions can invoke other functions, enabling the construction of complex programs from simpler components. This is **functional decomposition** (or modular programming).

```python
def square(x):
    """Calculate x²."""
    return x ** 2

def sum_of_squares(a, b):
    """Calculate a² + b²."""
    return square(a) + square(b)

import math
def distance_from_origin(x, y):
    """Calculate distance from origin: √(x² + y²)."""
    sum_sq = sum_of_squares(x, y)
    distance = math.sqrt(sum_sq)
    return distance

dist = distance_from_origin(3, 4)
print(f"Distance from origin to (3, 4): {dist}")
```

**Benefits:**

- Each function has a single, clear responsibility.
- Functions can be tested independently.
- Code reusability is maximized.
- Complex calculations are decomposed into comprehensible steps.

### Frequently used Python standard libraries

| Library      | Purpose                  | Example functions                  |
|--------------|--------------------------|------------------------------------|
| `math`       | Mathematical operations  | `sqrt()`, `sin()`, `pi`, `ceil()`  |
| `random`     | Random number generation | `randint()`, `choice()`, `shuffle()` |
| `statistics` | Statistical calculations | `mean()`, `median()`, `stdev()`    |

These are *standard* libraries shipped with Python. Third-party libraries (`numpy`, `pandas`, `matplotlib`, …) require separate installation.

## Tracing function execution

Tracing manual execution of code helps you understand program behavior. For functions, track:

1. The function invocation location.
2. The argument values passed.
3. Parameter–argument mapping.
4. Line-by-line execution within the function.
5. The return value.
6. The continuation point after the function completes.

## Common errors

!!! error "Omitting parentheses in function calls"
    ```python
    def greet():
        return "Hello!"

    message = greet         # references the function object
    print(message)          # <function greet at 0x...>

    message = greet()       # parentheses invoke the function
    print(message)          # "Hello!"
    ```
    Always include `()` when invoking a function.

!!! error "Argument count mismatch"
    ```python
    def add(a, b):
        return a + b

    add(5)         # TypeError: missing 1 required positional argument
    add(5, 3, 7)   # TypeError: takes 2 positional arguments but 3 were given
    add(5, 3)      # OK
    ```

!!! error "Missing return statement"
    ```python
    def double(x):
        result = x * 2
        # no return!

    answer = double(5)
    print(answer)   # None — not 10!
    ```
    If a function should produce a value, include a `return` statement.

!!! error "Incorrect indentation"
    All function-body statements must be indented consistently (4 spaces). Function calls align with `def`, not with the function body.

!!! error "Accessing local variables externally"
    ```python
    def calculate(x):
        result = x * 2
        return result

    answer = calculate(5)
    print(answer)   # 10
    print(result)   # NameError — `result` is local to the function
    ```
    Use the returned value; do not attempt to access function-internal variables.
