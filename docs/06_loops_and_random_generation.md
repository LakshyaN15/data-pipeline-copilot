# Loops and Random Data Generation

## Python Modules

A module is a file containing reusable Python code,
functions, classes or variables.

Python provides built-in modules through its standard
library.

Example:

```python
import random
```

## Random Module

The random module generates pseudo-random values.

### randint()

Generates a random integer between two inclusive bounds.

```python
random.randint(1, 10)
```

### choice()

Selects a random element from a non-empty sequence.

```python
random.choice(["Completed", "Pending", "Cancelled"])
```

## Dictionary Keys

The keys() method returns a view of all dictionary keys.

```python
products = {"Mouse": 799, "Keyboard": 999}

products.keys()
```

Convert dictionary keys into a list:

```python
list(products.keys())
```

## For Loops

A for loop iterates over elements in an iterable.

```python
for i in range(5):
    print(i)
```

## Range Function

range() represents a sequence of integers.

```python
range(5)        # 0 through 4
range(1, 5)     # 1 through 4
range(0, 10, 2) # 0, 2, 4, 6, 8
```

The stopping value is excluded.

## List Append

append() adds an element to the end of a list.

```python
orders = []

orders.append({"order_id": 1001})
```

## Business Rules in Synthetic Data

Synthetic datasets should follow realistic constraints
rather than generating completely independent values.

Examples:

- Order IDs should be unique.
- Product prices should match the product catalogue.
- Quantities should be positive.
- Total amount should equal quantity multiplied by price.
- Order status should belong to an approved set.

Following business rules makes synthetic data useful
for realistic pipeline testing.

## F-Strings

F-strings provide a readable way to insert variables
and expressions into strings.

```python
name = "Lakshya"
print(f"Hello, {name}")
```

Expressions can also be evaluated:

```python
print(f"Total records: {len(orders)}")
```

The escape sequence \n inserts a new line.

## Accumulator Pattern

An accumulator collects results across multiple
iterations of a loop.

```python
orders = []

for i in range(10):
    order = {"order_id": 1001 + i}
    orders.append(order)
```

The list must be initialized outside the loop so
that previous records are retained.

Creating the list inside the loop would reset it
during each iteration.

## Time and Space Complexity

Generating n orders requires:

- Time complexity: O(n)
- Space complexity: O(n)

The loop executes n times, and the list stores
n dictionary objects of a fixed number of fields.