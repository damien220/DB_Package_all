# How to Use the `PostgresDatabase` Class

This document provides instructions and examples on how to use the `PostgresDatabase` class for interacting with a PostgreSQL database.

## 1. Getting an Instance

The recommended approach is to use the factory pattern provided by the package:

```python
from db_accessor import get_database

db = get_database("postgres")
```

## 2. Connecting to the Database

To connect, use the `connect` method with a dictionary containing the connection parameters for your PostgreSQL database. The connection is best managed with a `with` statement to ensure it's properly closed.

```python
connection_params = {
    "dbname": "mydb",
    "user": "myuser",
    "password": "mypassword",
    "host": "localhost",
    "port": "5432"
}

with db.connect(connection_params):
    # Database operations go here
    print(f"Successfully connected to {connection_params['dbname']}")
```

## 3. Creating a Table

This class **does not** automatically create tables. You are responsible for defining and creating your table schema. You can do this using the `execute_custom_query` method.

Here's an example of how you might create a `users` table:

```python
with db.connect(connection_params):
    db.execute_custom_query("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL
        )
    """)
    db.connection.commit()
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
from db_accessor import get_database

# --- 1. Setup ---
connection_params = {
    "dbname": "testdb",
    "user": "testuser",
    "password": "testpassword",
    "host": "localhost",
    "port": "5432"
}

# --- 2. Use the Database Accessor ---
db = get_database("postgres")

with db.connect(connection_params):
    print("Dropping existing users table if it exists...")
    db.execute_custom_query("DROP TABLE IF EXISTS users")
    db.connection.commit()

    print("Creating table \'users\'...")
    db.execute_custom_query("""
        CREATE TABLE users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL
        )
    """)
    db.connection.commit()
    print("Table \'users\' created successfully.")


    print("\n--- Performing CRUD Operations ---")
    
    # Create
    print("Creating user \'Bob\'...")
    db.create("users", {"name": "Bob", "email": "bob@example.com"})
    
    # Read
    print("Reading user \'Bob\'...")
    user_list = db.read("users", {"name": "Bob"})
    if user_list:
        print(f"Found: {user_list[0]}")
    
    # Update
    print("Updating user \'Bob\'s email...")
    db.update("users", {"name": "Bob"}, {"email": "bob.updated@example.com"})
    
    # Verify Update
    updated_user = db.read("users", {"name": "Bob"})[0]
    print(f"Verified update: {updated_user}")
    
    # Delete
    print("Deleting user \'Bob\'...")
    db.delete("users", {"name": "Bob"})
    
    # Verify Deletion
    deleted_user = db.read("users", {"name": "Bob"})
    if not deleted_user:
        print("User \'Bob\' successfully deleted.")

print("\n--- Example complete ---")
```