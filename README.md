# DB Accessor

A unified, database-agnostic Python package that provides a single interface for interacting with multiple database types. Write once, deploy anywhere - switch between SQLite, PostgreSQL, MySQL, MongoDB, and Redis without changing your application code.

## Features

- **Unified Interface**: Single API for all supported databases
- **Factory Pattern**: Simple database instantiation using string identifiers
- **Context Manager Support**: Automatic connection management
- **Transaction Support**: Consistent transaction API across databases
- **Type Flexibility**: Works with both relational and non-relational databases
- **Easy to Extend**: Add new database implementations following the abstract base class

## Supported Databases

- **SQLite** - Lightweight, file-based database
- **PostgreSQL** - Advanced open-source relational database
- **MySQL** - Popular open-source relational database
- **MongoDB** - Document-oriented NoSQL database
- **Redis** - In-memory key-value data store

## Installation

Install the package in development mode:

```bash
pip install -e .
```

Or install dependencies separately:

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from db_accessor import get_database, list_available_databases

# Discover available databases
print(list_available_databases())
# Output: ['sqlite', 'postgres', 'mysql', 'mongodb', 'redis']

# Get a database instance using the factory
db = get_database("sqlite")

# Connect and use with context manager (automatic cleanup)
with db.connect({"file": "my_app.db"}):
    # Create a record
    db.create("users", {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "age": 28
    })

    # Read records
    users = db.read("users", {"name": "Alice Johnson"})
    print(users)

    # Update records
    db.update("users", {"name": "Alice Johnson"}, {"age": 29})

    # Delete records
    db.delete("users", {"email": "alice@example.com"})

# Connection automatically closed after the with block
```

## Database-Specific Connection Parameters

### SQLite
```python
db = get_database("sqlite")
db.connect({"file": "database.db"})  # or ":memory:" for in-memory database
```

### PostgreSQL
```python
db = get_database("postgres")
db.connect({
    "dbname": "mydb",
    "user": "myuser",
    "password": "mypassword",
    "host": "localhost",
    "port": 5432
})
```

### MySQL
```python
db = get_database("mysql")
db.connect({
    "database": "mydb",
    "user": "myuser",
    "password": "mypassword",
    "host": "localhost",
    "port": 3306
})
```

### MongoDB
```python
db = get_database("mongodb")
db.connect({
    "host": "localhost",
    "port": 27017,
    "database": "mydb"
})
```

### Redis
```python
db = get_database("redis")
db.connect({
    "host": "localhost",
    "port": 6379,
    "db": 0
})

# Note: Redis requires an 'id' field in all operations
db.create("users", {"id": "user1", "name": "Alice", "email": "alice@example.com"})
db.read("users", {"id": "user1"})
```

## Using Transactions

All databases support transaction operations:

```python
with db.connect(connection_params):
    try:
        db.begin_transaction()

        db.create("accounts", {"name": "Alice", "balance": 1000})
        db.create("accounts", {"name": "Bob", "balance": 500})
        db.update("accounts", {"name": "Alice"}, {"balance": 900})
        db.update("accounts", {"name": "Bob"}, {"balance": 600})

        db.commit()
    except Exception as e:
        db.rollback()
        print(f"Transaction failed: {e}")
```

**Note**: Transaction support varies by database:
- **SQLite, PostgreSQL, MySQL**: Full ACID transaction support
- **MongoDB**: Requires replica set or sharded cluster
- **Redis**: Limited transaction support; use pipelines for atomic operations

## Switching Databases

The beauty of DB Accessor is that you can switch databases with minimal code changes:

```python
# Development with SQLite
db = get_database("sqlite")
db.connect({"file": "dev.db"})

# Production with PostgreSQL
db = get_database("postgres")
db.connect({
    "dbname": "prod_db",
    "user": "prod_user",
    "password": "prod_password",
    "host": "db.example.com",
    "port": 5432
})

# The rest of your code remains the same!
db.create("users", {"name": "Alice", "email": "alice@example.com"})
```

## Architecture

The package uses two powerful design patterns:

1. **Factory Pattern**: The `get_database()` function returns the appropriate database implementation based on a string identifier, hiding the complexity of object creation.

2. **Abstract Base Class**: All database implementations inherit from `AbstractDatabase`, ensuring they provide a consistent interface for CRUD operations, connection management, and transactions.

This architecture makes the package highly maintainable and extensible.

## Documentation

- **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Comprehensive guide with examples for all operations
- **[DB_Strategy.md](DB_Strategy.md)** - Original design strategy and architectural decisions
- **[factory.md](factory.md)** - Detailed explanation of the factory pattern implementation
- **[tests/TESTING_GUIDE.md](tests/TESTING_GUIDE.md)** - Guide for running and writing tests
- **[CLAUDE.md](CLAUDE.md)** - Development guide for contributors

## Running Tests

The package includes comprehensive tests for all database implementations:

```bash
# Run all tests
PYTHONPATH=src pytest

# Run tests for a specific database
PYTHONPATH=src pytest tests/test_sqlite.py
PYTHONPATH=src pytest tests/test_postgres.py

# Run with verbose output
PYTHONPATH=src pytest -v

# Run specific test function
PYTHONPATH=src pytest tests/test_sqlite.py::TestSqliteDatabase::test_create_and_read
```

**Note**: PostgreSQL, MySQL, MongoDB, and Redis tests require running database servers. See [tests/TESTING_GUIDE.md](tests/TESTING_GUIDE.md) for setup instructions.

## Requirements

- Python >= 3.8
- mysql-connector-python
- psycopg2-binary
- pymongo
- redis

## Contributing

Contributions are welcome! To add support for a new database:

1. Create a new implementation class in `src/db_accessor/relational/` or `src/db_accessor/non_relational/`
2. Inherit from `AbstractDatabase` and implement all abstract methods
3. Register your implementation in `src/db_accessor/factory.py`
4. Add tests in the `tests/` directory
5. Update this README with the new database information

## License

This project is licensed under the MIT License.

## Project Status

This package is currently in development (v0.1.0). While the core functionality is complete and tested, the API may change before the 1.0.0 release.

## Support

For bugs and feature requests, please open an issue on the project's issue tracker.
