
# How to Use the Database Accessor Package

This guide explains how a developer can integrate and use this package in their applications.

## 1. Installation

Since the package is under development and not yet available on PyPI, you would typically install it in an editable mode from the local source code. This allows you to make changes to the package and have them immediately reflected in your application.

```bash
pip install -e .
```

*(Note: This requires a `pyproject.toml` or `setup.py` file, which is one of the next steps in our development plan.)*

## 2. Discover Available Databases

To see which database implementations are available in the package, you can use the `list_available_databases` function.

```python
from db_accessor import list_available_databases

available_dbs = list_available_databases()
print(f"Supported databases: {available_dbs}")
# Expected output: Supported databases: ['sqlite', 'postgres', 'mysql', 'mongodb', 'redis']
```

## 3. Get a Database Instance

Use the `get_database` factory function to get an instance of the desired database accessor. This function takes a string identifier for the database type.

```python
from db_accessor import get_database

# Get an instance of the SQLite database accessor
db = get_database("sqlite")
```

## 4. Connect to the Database

The recommended way to manage connections is by using a `with` statement, which ensures that the connection is automatically opened and closed. The `connect` method accepts a dictionary of connection parameters, which varies depending on the database type.

For SQLite, you would provide the path to the database file:

```python
connection_params = {"file": "my_app.db"}

with db.connect(connection_params):
    # Your database operations go here
    print("Connection successful!")
```

## 5. Perform CRUD Operations

Once connected, you can use the standardized methods to interact with the database.

*   **Create**: `create(table_name, data)`
*   **Read**: `read(table_name, criteria)`
*   **Update**: `update(table_name, criteria, data)`
*   **Delete**: `delete(table_name, criteria)`

```python
with db.connect(connection_params):
    # Create a new record
    db.create("users", {"name": "Alice", "email": "alice@example.com"})

    # Read the record
    user = db.read("users", {"name": "Alice"})
    print(f"Found user: {user}")

    # Update the record
    db.update("users", {"name": "Alice"}, {"email": "new.email@example.com"})

    # Delete the record
    db.delete("users", {"name": "Alice"})
```

## 6. Manage Transactions

For operations that need to be atomic (all succeed or all fail together), you can use the transaction management methods.

*   **Begin Transaction**: `begin_transaction()`
*   **Commit**: `commit()`
*   **Rollback**: `rollback()`

```python
with db.connect(connection_params):
    try:
        db.begin_transaction()
        db.create("accounts", {"user": "Alice", "balance": 100})
        db.create("accounts", {"user": "Bob", "balance": 200})
        db.commit()
        print("Transaction successful.")
    except Exception as e:
        print(f"Transaction failed: {e}")
        db.rollback()
```

This workflow provides a consistent and straightforward way to handle data persistence, regardless of the underlying database technology.
