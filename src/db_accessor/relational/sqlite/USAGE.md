# How to Use the `SqliteDatabase` Class

This document provides instructions and examples on how to use the `SqliteDatabase` class for interacting with a SQLite database.

## 1. Getting an Instance

While you can instantiate the class directly, the recommended approach is to use the factory pattern provided by the package:

```python
from db_accessor import get_database

db = get_database("sqlite")
```

## 2. Connecting to the Database

To connect, use the `connect` method with a dictionary containing the `file` key, which specifies the path to your SQLite database file. The connection is best managed with a `with` statement to ensure it's properly closed.

```python
db_file = "my_database.db"
connection_params = {"file": db_file}

with db.connect(connection_params):
    # Database operations go here
    print(f"Successfully connected to {db_file}")
```

## 3. Creating a Table

This class **does not** automatically create tables. You are responsible for defining and creating your table schema. You can do this using standard `sqlite3` operations.

Here's an example of how you might create a `users` table:

```python
import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

conn.commit()
conn.close()
```

## 4. CRUD Operations

Once connected, you can perform Create, Read, Update, and Delete operations.

### Create

To insert a new record, use the `create` method.

```python
with db.connect(connection_params):
    db.create("users", {"name": "Alice", "email": "alice@example.com"})
```

### Read

To read records, use the `read` method with a query dictionary. It returns a list of dictionaries.

```python
with db.connect(connection_params):
    users = db.read("users", {"name": "Alice"})
    for user in users:
        print(user)
```

### Update

To update records, use the `update` method. It requires a query to find the records and a dictionary with the new data.

```python
with db.connect(connection_params):
    db.update("users", {"name": "Alice"}, {"email": "alice.new@example.com"})
```

### Delete

To delete records, use the `delete` method with a query to specify which records to remove.

```python
with db.connect(connection_params):
    db.delete("users", {"name": "Alice"})
```

## 5. Full Example

Here is a complete example that ties everything together:

```python
import sqlite3
from db_accessor import get_database

# --- 1. Setup ---
db_file = "my_app_database.db"
connection_params = {"file": db_file}

# --- 2. Create Table Schema ---
conn = sqlite3.connect(db_file)
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")
conn.commit()
conn.close()
print("Table 'users' created successfully.")

# --- 3. Use the Database Accessor ---
db = get_database("sqlite")

with db.connect(connection_params):
    print("\n--- Performing CRUD Operations ---")
    
    # Create
    print("Creating user 'Bob'...")
    db.create("users", {"name": "Bob", "email": "bob@example.com"})
    
    # Read
    print("Reading user 'Bob'...")
    user_list = db.read("users", {"name": "Bob"})
    if user_list:
        print(f"Found: {user_list[0]}")
    
    # Update
    print("Updating user 'Bob's email...")
    db.update("users", {"name": "Bob"}, {"email": "bob.updated@example.com"})
    
    # Verify Update
    updated_user = db.read("users", {"name": "Bob"})[0]
    print(f"Verified update: {updated_user}")
    
    # Delete
    print("Deleting user 'Bob'...")
    db.delete("users", {"name": "Bob"})
    
    # Verify Deletion
    deleted_user = db.read("users", {"name": "Bob"})
    if not deleted_user:
        print("User 'Bob' successfully deleted.")

print("\n--- Example complete ---")

