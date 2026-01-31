# How to Use the MongoDB Database Accessor

This guide explains how to use the `MongoDBDatabase` accessor in your applications.

## 1. Prerequisites

**To use this accessor, you must have a MongoDB server instance running and accessible to your application.** The tests for this implementation will fail if a connection to a MongoDB server cannot be established.

## 2. Get a Database Instance

Use the `get_database` factory function to get an instance of the `MongoDBDatabase` accessor.

```python
from db_accessor import get_database

db = get_database("mongodb")
```

## 3. Connect to the Database

The `connect` method accepts a dictionary of connection parameters. For MongoDB, the essential parameters are:
- `host`: The hostname or IP address of the MongoDB server (defaults to "localhost").
- `port`: The port number of the server (defaults to 27017).
- `database`: The name of the database to use.

```python
connection_params = {
    "host": "localhost",
    "port": 27017,
    "database": "my_app_db"
}

with db.connect(connection_params):
    # Your database operations go here
    print("Connection to MongoDB successful!")
```

## 4. Perform CRUD Operations

The standard CRUD methods are implemented as follows:

- **Create**: `create(collection_name, data_dict)`
- **Read**: `read(collection_name, query_dict)`
- **Update**: `update(collection_name, query_dict, new_data_dict)`
- **Delete**: `delete(collection_name, query_dict)`

### Example:

```python
with db.connect(connection_params):
    # Create a document
    db.create("users", {"name": "Alice", "role": "admin"})

    # Read documents
    admins = db.read("users", {"role": "admin"})
    print(f"Found admins: {admins}")

    # Update a document
    db.update("users", {"name": "Alice"}, {"role": "editor"})

    # Delete a document
    db.delete("users", {"name": "Alice"})
```

## 5. Custom Queries

You can execute custom queries, such as aggregation pipelines, using the `execute_custom_query` method.

```python
with db.connect(connection_params):
    # Example of an aggregation pipeline
    pipeline = [
        {"$match": {"role": "admin"}},
        {"$count": "admin_count"}
    ]
    
    query_details = {
        "collection": "users",
        "query": pipeline,
        "type": "aggregate"
    }

    result = db.execute_custom_query(query_details)
    print(f"Aggregation result: {result}")
```