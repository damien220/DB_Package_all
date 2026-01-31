# Reusable Database Accessor Package Strategy

This document outlines the strategy for creating a reusable Python package for database interaction, designed to be database-agnostic and easily extensible.

## Proposed Package Hierarchy

The package will use a directory structure that separates the abstract interface from concrete implementations. This allows for clear separation of concerns and makes it easy to add support for new databases.

```
db_package/
├── src/
│   └── db_accessor/
│       ├── __init__.py
│       ├── base.py             # Abstract Base Classes (ABC)
│       ├── relational/
│       │   ├── __init__.py
│       │   ├── postgres/
│       │   │   ├── __init__.py
│       │   │   └── implementation.py
│       │   ├── mysql/
│       │   │   ├── __init__.py
│       │   │   └── implementation.py
│       │   └── sqlite/
│       │       ├── __init__.py
│       │       └── implementation.py
│       └── non_relational/
│           ├── __init__.py
│           ├── mongodb/
│           │   ├── __init__.py
│           │   └── implementation.py
│           └── redis/
│               ├── __init__.py
│               └── implementation.py
├── pyproject.toml              # Package metadata and dependencies
└── README.md
```

## Logic Splitting and Class Structure

The core principle is to define a common "contract" that all database implementations must adhere to.

### 1. Abstract Base Classes (`base.py`)

This file will contain an `AbstractDatabase` class using Python's `abc` module. It will define the methods that every database implementation must have.

```python
from abc import ABC, abstractmethod

class AbstractDatabase(ABC):
    """
    An abstract class to define the interface for a database connection.
    """
    @abstractmethod
    def connect(self, connection_details: dict):
        """Establishes a connection to the database."""
        pass

    @abstractmethod
    def disconnect(self):
        """Closes the database connection."""
        pass

    # --- CRUD Operations ---

    @abstractmethod
    def create(self, collection: str, data: dict):
        """Inserts a new record."""
        pass

    @abstractmethod
    def read(self, collection: str, query: dict):
        """Reads one or more records."""
        pass

    @abstractmethod
    def update(self, collection: str, query: dict, data: dict):
        """Updates one or more records."""
        pass

    @abstractmethod
    def delete(self, collection: str, query: dict):
        """Deletes one or more records."""
        pass
```

### 2. Concrete Implementations

Each supported database will have its own implementation file.

*   **Relational (PostgreSQL, MySQL, SQLite):** These classes will implement the `AbstractDatabase` interface. They will likely use a library like **SQLAlchemy Core** to translate the abstract CRUD calls into SQL queries. The `collection` parameter will map to a table name. For SQLite, the connection details would simply be the path to the database file.

*   **Non-Relational (MongoDB, Redis):** These classes will also implement the `AbstractDatabase` interface. They will use database-specific drivers (e.g., `pymongo` for MongoDB). The `collection` parameter maps directly to a MongoDB collection or a similar concept in other NoSQL databases.

This strategy ensures that the application logic can be written independently of the underlying database, allowing for greater flexibility and easier maintenance.
