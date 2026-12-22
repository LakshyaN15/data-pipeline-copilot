# Python Lists and Nested Data Structures

## What is a List?

A list is an ordered, mutable collection of elements.

```python
numbers = [10, 20, 30]
```

Properties:

- Maintains insertion order.
- Allows duplicate values.
- Supports indexing.
- Can contain different data types.
- Can be modified after creation.

## Indexing

Python uses zero-based indexing.

```python
numbers[0]   # First element
numbers[1]   # Second element
numbers[-1]  # Last element
```

## Common List Operations

Append an element:

```python
numbers.append(40)
```

Count elements:

```python
len(numbers)
```

Update an element:

```python
numbers[0] = 100
```

## List of Dictionaries

A list of dictionaries is a nested data structure
commonly used to represent multiple structured records.

```python
orders = [
    {"order_id": 1001, "quantity": 2},
    {"order_id": 1002, "quantity": 5}
]
```

Access a record:

```python
orders[0]
```

Access a specific field within a record:

```python
orders[0]["quantity"]
```

## Real-World Applications

- JSON API responses
- Database query results
- ETL pipeline records
- Configuration management
- AI tool responses
- LLM evaluation datasets

## Common Errors

IndexError:
Occurs when an invalid list index is accessed.

KeyError:
Occurs when a nonexistent dictionary key is accessed.

NameError:
Occurs when an undefined name is accessed.