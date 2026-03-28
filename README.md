# SQLAlchemy Relational Databases Assignment

## Table of Contents

1. [Introduction](#introduction)
2. [Features](#features)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Usage](#usage)

## Introduction

This project is a beginner-friendly Python assignment that demonstrates how to work with **relational databases** using **SQLAlchemy** — a popular Python ORM (Object Relational Mapper).

The project models a simple online shop with three related tables: **Users**, **Products**, and **Orders**. It covers how to define database models, insert sample data, and perform common CRUD operations (Create, Read, Update, Delete) using Python — all backed by a local SQLite database (`shop.db`).

The goal is to understand how Python classes can represent database tables and how SQLAlchemy handles the relationship between them without writing raw SQL.


## Features

- **Relational database models** — Three tables (`users`, `products`, `orders`) with foreign key relationships defined in Python classes.
- **ORM relationships** — `User` ↔ `Order` ↔ `Product` linked using SQLAlchemy `relationship()`.
- **Sample data insertion** — Pre-built users, products, and orders ready to be added to the database.
- **Retrieve all users** — Query and print every user's ID, name, and email.
- **Retrieve all products** — Query and print every product's name and price.
- **Retrieve all orders** — Query and print each order showing the user's name, product name, and quantity.
- **Update a product's price** — Find a product by ID and update its price in the database.
- **Delete a user by ID** — Safely remove a user and all their associated orders from the database.


## Prerequisites

Make sure you have the following installed before running the project:

- [Python 3.8+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/) (comes with Python)
- [SQLAlchemy](https://www.sqlalchemy.org/)

## Usage

### Inserting Sample Data

Sample users, products, and orders are defined in the script. To add them to the database, uncomment the `session.add()` and `session.commit()` lines in the **DATA INSERTIONS** section, run the script once, then comment them back out to avoid duplicates.

```python
session.add(lino)
session.add(daisy)
# ... etc
session.commit()
```

### Running Queries

At the bottom of the file, uncomment whichever function you want to run:

```python
show_all_users()                          # Print all users
show_all_products()                       # Print all products
show_all_orders()                         # Print all orders with user and product info
change_product_price(product_id=1, new_price=70)  # Update a product's price
remove_user(user_id=2)                    # Delete a user and their orders
```

### Example Output

```
All Users
User ID: 1, Name: Lino, Email: lz@gmail.com
User ID: 2, Name: Daisy, Email: ds@gmail.com

All Products
Product: Shoes, Price: $65
Product: Pants, Price: $28
Product: Shirt, Price: $25

All Orders
Order ID: 1, User: Lino, Product: Shoes, Quantity: 1
Order ID: 2, User: Daisy, Product: Pants, Quantity: 2
Order ID: 3, User: Lino, Product: Shirt, Quantity: 3
Order ID: 4, User: Daisy, Product: Shoes, Quantity: 4
