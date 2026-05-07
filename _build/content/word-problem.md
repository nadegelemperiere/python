---
slug: word-problem
title: Word problem solving
section: Methodology
section_id: methodology
order: 1
---

## What is a word problem?

A word problem describes a real-world situation in everyday language. Your job is to translate that situation into Python that can analyze data and solve the problem.

In data science, code written to solve a problem must do more than compute an answer for the specific numbers in the statement. It should handle different data — the data you have today, new data you collect tomorrow, or any similar data in the future.

!!! note "The golden rule"
    **Variables hold the raw data from the problem. Python performs the calculations.**

    Pre-calculating values manually defeats the purpose of writing adaptable code. When Python performs the computations, the code adapts as data changes.

## The five-step method

### 1 — Read & understand

Read the problem carefully and identify:

- **Given information** — what data do you have?
- **Goal** — what must be found or computed?
- **Constraints** — are there conditions or limits?

### 2 — Extract data & units

List all numerical values *with their units*. A small table is often the cleanest way:

- Each number is recorded with its unit (dollars, meters, seconds, …).
- Conversion factors are noted.
- The meaning of each number is identified.

### 3 — Name variables & assign raw data

Variables should store the **original data** from step 2 — not pre-computed results.

Descriptive variable names should include units:

- ✅ `price_in_dollars`, `distance_km`, `time_seconds`
- ❌ `x`, `p`, `num`

Variables represent the changeable parts of the problem. Storing original data lets Python recalculate when values change.

### 4 — Plan the calculation

Before coding, write the formula or algorithm in plain language:

- What mathematical operations are needed?
- In what order should calculations occur?
- Will intermediate results be needed?

### 5 — Implement & verify

Write the code following the plan from step 4:

- Store intermediate results in named variables.
- Add comments to explain the logic.
- Test on values you can predict.
- Check the answer for *reasonableness*.

## Worked example — the pizza party

> A school class of 24 students is ordering pizza for a party. Each large pizza costs $12.50 and has 8 slices. Each student eats an average of 3 slices. There is an 8 % sales tax, and the class wants to add a 15 % tip on the pre-tax amount. Calculate the total cost per student.

### Step 1 — Read & understand

- **Given.** 24 students, 3 slices/student, 8 slices/pizza, $12.50/pizza, 8 % tax, 15 % tip.
- **Goal.** Total cost per student.
- **Constraints.** Account for tax and tip correctly.

### Step 2 — Extract data & units

| Quantity              | Value | Unit    |
|-----------------------|------:|---------|
| Number of students    |    24 |         |
| Slices per student    |     3 |         |
| Slices per pizza      |     8 |         |
| Price per pizza       | 12.50 | dollars |
| Sales tax rate        |  0.08 |         |
| Tip rate              |  0.15 |         |

### Step 3 — Name variables

```python
number_of_students = 24
slices_per_student = 3
slices_per_pizza = 8
price_per_pizza_dollars = 12.50
sales_tax_rate = 0.08
tip_rate = 0.15
```

### Step 4 — Plan the calculation

1. Total slices needed = students × slices/student.
2. Pizzas needed = ceil(total slices / slices per pizza).
3. Subtotal = pizzas × price per pizza.
4. Tip = subtotal × tip rate.
5. Tax = subtotal × tax rate.
6. Total = subtotal + tip + tax.
7. Cost per student = total / number of students.

### Step 5 — Implement & verify

```python
number_of_students = 24
slices_per_student = 3
slices_per_pizza = 8
price_per_pizza_dollars = 12.50
sales_tax_rate = 0.08
tip_rate = 0.15

total_slices_needed = number_of_students * slices_per_student
pizzas_needed = (total_slices_needed // slices_per_pizza + 1)

subtotal_dollars = pizzas_needed * price_per_pizza_dollars
tip_dollars = subtotal_dollars * tip_rate
tax_dollars = subtotal_dollars * sales_tax_rate
total_cost_dollars = subtotal_dollars + tip_dollars + tax_dollars
cost_per_student_dollars = total_cost_dollars / number_of_students

print("=== PIZZA PARTY COST BREAKDOWN ===")
print("Total slices needed:", total_slices_needed)
print("Pizzas to order:", pizzas_needed)
print("Subtotal: $", subtotal_dollars)
print("Tip (15%): $", tip_dollars)
print("Tax (8%):  $", tax_dollars)
print("Total cost: $", total_cost_dollars)
print("Cost per student: $", cost_per_student_dollars)
```

### Verification

- 9 pizzas for 24 students eating 3 slices each — reasonable ✓
- About $5.77 per student with tax and tip — realistic ✓
- Tip and tax percentages are applied to the pre-tax amount ✓

## Common errors to avoid

!!! error "Non-descriptive variable names"
    ```python
    x = 24
    y = 3
    z = x * y    # what does this calculate?
    ```
    vs.
    ```python
    number_of_students = 24
    slices_per_student = 3
    total_slices = number_of_students * slices_per_student
    ```

!!! error "Omitting units"
    Always include units in variable names. Verify unit consistency. When mixing units (meters and kilometers, …), convert first.

!!! error "Failing to verify"
    Always sanity-check the answer in real-world context. If `cost_per_student = $10,000`, something is wrong.

!!! success "Take-away"
    The key to solving word problems is **systematic translation** from natural language to code. Take your time on each step, and always verify your work.
