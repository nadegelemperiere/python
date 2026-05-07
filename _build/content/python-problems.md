---
slug: python-problems
title: Problems
section: Python Lessons
section_id: python
order: 8
---

## How to work on these problems

This page collects 25 self-contained problems that combine the concepts you learned across the Python lessons. Each problem describes a small real-world situation and asks you to translate it into clean, reusable code.

For every problem you should:

1. Read carefully and list the data, the goal, and the constraints.
2. Name your variables — include the unit when relevant.
3. Plan the calculation in plain language **before** writing code.
4. Implement, test on a value you can predict, and verify the result.

Solutions go in a Colab notebook organized as **text cell → code cell → text cell** (statement, code, conclusion).

## Problem 001 — Stopping distance

Estimate the stopping distance (in meters) of a vehicle on a dry road from its speed (in km/h):

1. Divide the speed by 404.
2. Add `1/7` to the result.
3. Multiply the result by twice the speed.

**Tasks**

- Code this calculation as a function.
- By successive trials, find the speed (to the nearest 1 km/h) that gives a stopping distance of about 113 m.
- Write a second function that lets the user choose road conditions (dry vs. wet — divide the speed by 202 instead of 404).

## Problem 002 — Rice on a chessboard

Place 1 grain of rice on the first square, 2 on the second, 4 on the third, then keep doubling. One grain weighs 0.06 g.

- Write a function returning the total mass of rice on the chessboard.
- According to legend this exceeds 5,000 years of rice production in China — verify and discuss.

## Problem 003 — Card castle

Use the standard pattern to count cards in a card castle.

- Write an algorithm that returns the total number of cards needed for a castle with `n` levels.
- By successive trials, find the tallest castle that can be built with two decks of 52 cards.

## Problem 004 — Cannonball pyramid

Write a function that returns the number of cannonballs in a square-base pyramid of side `n`. Test on values you can predict.

## Problem 005 — Candy dispenser

Every three days the baker's son takes some candies from the dispenser. The first time he took 1, then one more each next time. Every Sunday his father refills the machine with 30 candies. He took the first one on a Monday; the day before, the dispenser contained 50 candies, and the baker sells 2 candies per day.

After how long is the dispenser empty?

## Problem 006 — Bank comparison

- Bank A: +1.5 % per year, no fees.
- Bank B: +2.5 % per year, €55 fees per year.

Lola wants to invest €5,000.

- Which bank wins after 2 years?
- The advisor of bank B claims B becomes more profitable in the long run. After how many years?

## Problem 007 — Armstrong numbers

An *Armstrong number* (cubic number) equals the sum of the cubes of its digits. Example: 153.

- Write a function `is_armstrong(n)`.
- List all Armstrong numbers between 0 and 499.

## Problem 008 — Dice game (Monte Carlo)

Roll a 6-faced red die (1–6) and a 4-faced blue die (0–3). Subtract blue from red. You win if the difference is `≤ 1`.

```python
import random
random.seed()

d6 = random.randint(1, 6)
d4 = random.randint(0, 3)
```

- Simulate one round.
- Simulate 100,000 games and count the number won.
- Experimentally, do you have a higher chance of winning or losing?

## Problem 009 — Space-shuttle tank

The tank is a cylinder of height 40 m topped with a half-sphere.

- Show that for `r = 3 m`, the volume is `378π m³` (LaTeX welcome).
- Find the smallest `r` (to the nearest 0.1 m) such that the tank holds at least 3,000 m³ of fuel.

## Problem 010 — Mystery function

```python
def pg_div(a, b):
    d = 1
    while d != 0:
        d = a - b
        if d < b:
            a = b
            b = d
        else:
            a = d
    return a
```

- Reproduce the function. What does `pg_div(25, 15)` return? `pg_div(48, 32)`?
- Explain what this function computes (try more values if needed).
- Use it to write a program that asks for the numerator `n` and denominator `p` of a positive fraction (with `p ≠ 0`) and displays the irreducible form.

## Problem 011 — Metal washer

A washer has width `l` (mm) and inner radius `r` (mm). The inner radius is always 10 mm greater than the width.

- Compute the area of a washer of width 3 mm.
- Write a function `area(width)`.
- Find the largest washer whose area is `≤ 5000 mm²`.

## Problem 012 — Factorial

Helena wrote a function `fact(n)` returning the product of integers from 1 to `n`.

- Predict `fact(5)` and `fact(10)` without coding.

Bob's buggy version:

```python
def fact():
    res = 1
    for facteur in range(1, n):
        res = res * facteur
    return n
```

- Spot and fix the bugs. Verify on `fact(5)` and `fact(10)`.

## Problem 013 — Painter rates

€30/m² up to 100 m², then €25/m² beyond. VAT: 10 % if the house is older than 2 years, 20 % otherwise.

- Cost of repainting 150 m² in a 3-year-old house?
- Function returning the total cost from raw inputs.

## Problem 014 — Tomato wholesaler

€1.40/kg up to 100 kg. Each additional kg charged €1.10. Beyond 300 kg, 10 % discount with a loyalty card.

- Price for 350 kg with a loyalty card?
- Function returning the order price.

## Problem 015 — Bamboo growth

A bamboo is 100 cm tall on July 1st. On day 1 it grows 80 cm; each day after, growth is 25 % less than the previous day.

- Height after 3 days?
- Program returning the height as a function of the number of elapsed days.
- Will the bamboo exceed 5 m by September 1st?

## Problem 016 — Cosine approximation

Approximate `cos(x)` with its Taylor series. Stop when the difference between two consecutive terms is `≤ 10⁻⁴`.

- Write a function returning `n!`.
- Write `approximate_cos(x)` for `x ∈ [-1, 1]`.

## Problem 017 — Income tax (France 2025)

Single person earning `< €150,000`/year. First deduct 10 % from declared income, then apply bracket tax:

| Bracket            | Rate |
|--------------------|:----:|
| 0 – 11,497         |  0 % |
| 11,497 – 29,315    | 11 % |
| 29,315 – 83,823    | 30 % |
| > 83,823           | 41 % |

- Verify that an income of €35,000 yields €2,615.48 of tax.
- Function returning tax for a given income.
- Compute tax for €50,000 and €100,000.

## Problem 018 — Hiker

Initial speed 6 km/h. Speed decreases by 2 % every minute, never below 3 km/h.

- Distance covered during minutes 1, 2, 3, 10?
- Function `distance(t)` returning the distance covered during the last minute.
- Total distance after 40 minutes.

## Problem 019 — "Slightly excessive" numbers

A number is *slightly excessive* if the sum of its divisors (excluding itself) exceeds it by exactly 1. Demonstrate that no such number exists between 1 and 20,000.

## Problem 020 — Syracuse pigeon

Starting altitude is an integer. After each meter horizontally:

- if altitude is **even**, divide by 2;
- if altitude is **odd**, multiply by 3 and add 1.

The Syracuse conjecture says the pigeon always ends up at altitude 1.

- Verify the conjecture for an altitude of 12. Horizontal distance covered?
- Write a function returning successive altitudes, the maximum altitude, and the horizontal distance.
- Among integer altitudes 1–1000, find the one yielding the longest horizontal distance.

## Problem 021 — Mouse population

A pair of adult mice settles in a wheat field. Each adult pair produces a baby pair (1M, 1F) per month. Maturation: baby → young (1 month) → adult (1 month). Reproduction occurs only spring + summer (6 months). The other 6 months: −20 % adults per month (rounded to the nearest pair).

- After how many months does the population exceed 100,000?

## Problem 022 — Abundant numbers

A number is *abundant* if it is strictly less than the sum of its divisors (excluding itself). Example: 12 < 1+2+3+4+6.

- Show 40 is abundant; 32 is not.
- Function returning `True` if a number is abundant. List all abundant numbers below 1,000.

## Problem 023 — Heron's square root

Watch the video on Heron's formula and the square-root algorithm. Write a function returning `sqrt(x)` for a positive `x` — without using `math.sqrt`.

## Problem 024 — Turtle exercises

The `turtle` library lets you control a virtual turtle that draws while moving. The provided notebook (FR or EN) guides you through a sequence of turtle exercises. Open it, copy its content into your own notebook, and complete it.

## Problem 025 — Monte Carlo π

Monte Carlo methods use random sampling to solve hard problems. The provided notebook (FR or EN) walks you through approximating π with random points in a square. Open it, copy its content into your own notebook, and complete it.
