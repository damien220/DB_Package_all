# How to Use the Redis Database Accessor

This guide explains how to use the `RedisDatabase` accessor in your applications.

## 1. Prerequisites

**To use this accessor, you must have a Redis server instance running and accessible to your application.** The tests for this implementation will fail if a connection to a Redis server cannot be established.

## 2. Get a Database Instance

Use the `get_database` factory function to get an instance of the `RedisDatabase` accessor.

```python
from db_accessor import get_database

db = get_database("redis")
```

## 3. Connect to the Database

The `connect` method accepts a dictionary of connection parameters. For Redis, the essential parameters are:
- `host`: The hostname or IP address of the Redis server (defaults to "localhost").
- `port`: The port number of the server (defaults to 6379).
- `db`: The database number to use (defaults to 0).

```python
connection_params = {
    "host": "localhost",
    "port": 6379,
    "db": 0
}

with db.connect(connection_params):
    # Your database operations go here
    print("Connection to Redis successful!")
```

## 4. Perform CRUD Operations

The CRUD methods for Redis are key-value based. The `collection` parameter is used as a prefix for the key, and your data **must** include an `id` field.

- **Create**: `create(collection_name, data_with_id)`
- **Read**: `read(collection_name, {"id": your_id})`
- **Update**: `update(collection_name, {"id": your_id}, new_data)`
- **Delete**: `delete(collection_name, {"id": your_id})`

### Example:

```python
with db.connect(connection_params):
    # Create an item
    user_data = {"id": "user123", "name": "Alice", "email": "alice@redis.com"}
    db.create("users", user_data)

    # Read the item
    retrieved_user = db.read("users", {"id": "user123"})
    print(f"Found user: {retrieved_user}")

    # Update the item
    updated_data = {"id": "user123", "name": "Alice Smith"}
    db.update("users", {"id": "user123"}, updated_data)

    # Delete the item
    db.delete("users", {"id": "user123"})
```

## 5. Custom Queries and Pipelines

You can execute any Redis command or a pipeline of commands for atomic operations.

### Single Command:
```python
with db.connect(connection_params):
    # Increment a counter
    db.execute_custom_query({"command": "incr", "args": ["my_counter"]})
```

### Pipeline:
```python
with db.connect(connection_params):
    # Perform multiple commands in a transaction
    pipeline_details = {
        "pipeline": [
            {"command": "set", "args": ["key1", "value1"]},
            {"command": "set", "args": ["key2", "value2"]},
            {"command": "get", "args": ["key1"]}
        ]
    }
    results = db.execute_custom_query(pipeline_details)
    print(f"Pipeline results: {results}")
```
