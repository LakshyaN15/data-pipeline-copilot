# Data Modeling and Synthetic Data

## What is a Dataset?

A dataset is a collection of related records containing
structured or unstructured information.

In a structured dataset:
- A row represents an individual record.
- A column represents an attribute of that record.

## What is a Schema?

A schema defines the structure of data, including
column names, data types and constraints.

Example:

| Column | Data Type |
|--------|-----------|
| order_id | Integer |
| product_name | String |
| unit_price | Float |

## What is Synthetic Data?

Synthetic data is artificially generated data designed
to represent realistic scenarios without using actual
customer or confidential information.

## Why Use Synthetic Data?

- Protect sensitive information.
- Test pipeline functionality.
- Simulate failure scenarios.
- Create reproducible test cases.
- Develop applications without production access.

## Python Dictionary

A dictionary is a collection of key-value pairs.

```python
order = {
    "order_id": 1001,
    "customer_id": 501
}
```

Accessing a dictionary value:

```python
order["order_id"]
```

Dictionaries are useful for representing structured
records, configuration settings and API responses.

## Data Quality

Data quality determines whether information is
accurate, complete, consistent and suitable for use.

Common data quality issues:

- Duplicate records
- Missing values
- Invalid data types
- Incorrect calculations
- Schema mismatches

## Accessing and Modifying Dictionaries

A dictionary stores information as key-value pairs.

Dictionary keys are not independent Python variables.

```python
product = {
    "quantity": 2,
    "price": 500
}
```

Accessing a value:

```python
product["quantity"]
```

Adding a new key:

```python
product["total"] = 1000
```

Updating an existing value:

```python
product["quantity"] = 3
```

Creating a calculated field:

```python
product["total"] = product["quantity"] * product["price"]
```

## NameError

A NameError occurs when Python attempts to access
a name that has not been defined.

Example:

```python
print(quantity)
```

If quantity has not been defined as a variable,
Python raises a NameError.

## Derived Fields

A derived field is a value calculated using one
or more existing fields.

Example:

total_amount = quantity * unit_price

Derived fields are commonly used in ETL pipelines,
data transformations and feature engineering.