# How to Test the Database Accessor Package

This document provides instructions on how to run the test suite for the database accessor package, with a focus on the `SqliteDatabase` implementation.

## 1. Overview

The test suite is built using the `pytest` framework. The primary goals of the test suite are:
- To ensure the correctness of each database implementation.
- To provide a consistent testing structure that can be easily extended to new database types.
- To use in-memory databases for testing where possible to ensure speed and avoid disk I/O.

## 2. Prerequisites

Before running the tests, you need to have `pytest` and other dependencies installed. The easiest way is to use the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## 3. Running the Tests

To run the test suite, navigate to the root directory of the project and execute the following command:

```bash
PYTHONPATH=src pytest
```

**Why `PYTHONPATH=src`?**

This part of the command tells Python to look for modules starting from the `src` directory. This is necessary because the project is not yet set up as an installable package, and it allows `pytest` to correctly import the `db_accessor` module.

You should see output indicating that the tests were collected and executed, ending with a summary of the results.

## 4. Test Structure

The tests are organized in the `tests/` directory with the following key files:

- **`tests/conftest.py`**: This is a special `pytest` file used to define fixtures that are shared across multiple test files. It's where we set up the database connections that our tests will use.

- **`tests/test_sqlite.py`**: This file contains the actual test cases for the `SqliteDatabase` class. Each test function covers a specific piece of functionality (e.g., creating a record, updating a record).

- **`tests/test_postgres.py`**: This file contains the test cases for the `PostgresDatabase` class.

- **`tests/test_mysql.py`**: This file contains the test cases for the `MySQLDatabase` class.

### The `sqlite_db` Fixture

In `conftest.py`, you will find the `sqlite_db` fixture. This fixture is responsible for:
1.  Creating an instance of `SqliteDatabase`.
2.  Connecting to a clean, **in-memory** SQLite database. This is great for testing because it's fast and automatically cleaned up.
3.  Creating a standard `users` table that the tests can use.
4.  Yielding the database instance to the test function.
5.  Automatically disconnecting from the database after the test is complete.

By using this fixture, each test function gets a fresh, pre-configured database instance, ensuring that tests are isolated from each other.

## 5. Testing the `PostgresDatabase`

To test the `PostgresDatabase` implementation, there are a few additional prerequisites.

### Prerequisites for Postgres Testing

1.  **Running PostgreSQL Instance:** You must have a PostgreSQL server running.
2.  **Database and User:** You need to create a database and a user for testing. The tests are configured to use the following credentials:
    *   **Database:** `testdb`
    *   **User:** `testuser`
    *   **Password:** `testpassword`
    *   **Host:** `localhost`
    *   **Port:** `5432`

### The `db_connection` Fixture

In `tests/test_postgres.py`, you will find the `db_connection` fixture. This fixture is responsible for:
1.  Creating an instance of `PostgresDatabase`.
2.  Connecting to the test PostgreSQL database.
3.  Creating a `test_users` table for the tests.
4.  Yielding the database instance to the test function.
5.  Dropping the `test_users` table and disconnecting from the database after the tests are complete.

### Running Only Postgres Tests

If you want to run only the tests for PostgreSQL, you can specify the test file:

```bash
PYTHONPATH=src pytest tests/test_postgres.py
```

## 6. Testing the `MySQLDatabase`

To test the `MySQLDatabase` implementation, there are a few additional prerequisites.

### Prerequisites for MySQL Testing

1.  **Running MySQL Instance:** You must have a MySQL server running.
2.  **Database and User:** You need to create a database and a user for testing. The tests are configured to use the following credentials:
    *   **Database:** `testdb`
    *   **User:** `testuser`
    *   **Password:** `testpassword`
    *   **Host:** `localhost`
    *   **Port:** `3306`

### The `db_connection` Fixture

In `tests/test_mysql.py`, you will find the `db_connection` fixture. This fixture is responsible for:
1.  Creating an instance of `MySQLDatabase`.
2.  Connecting to the test MySQL database.
3.  Creating a `test_users` table for the tests.
4.  Yielding the database instance to the test function.
5.  Dropping the `test_users` table and disconnecting from the database after the tests are complete.

### Running Only MySQL Tests

If you want to run only the tests for MySQL, you can specify the test file:

```bash
PYTHONPATH=src pytest tests/test_mysql.py
```

## 7. Testing the `MongoDBDatabase`

To test the `MongoDBDatabase` implementation, there are a few additional prerequisites.

### Prerequisites for MongoDB Testing

1.  **Running MongoDB Instance:** You must have a MongoDB server running.
2.  **Connection Details:** The tests are configured to use the following connection details:
    *   **Database:** `testdb`
    *   **Host:** `localhost`
    *   **Port:** `27017`

### The `db` Fixture

In `tests/test_mongodb.py`, you will find the `db` fixture. This fixture is responsible for:
1.  Creating an instance of `MongoDBDatabase`.
2.  Connecting to the test MongoDB database.
3.  Cleaning up the `users` collection before and after each test.
4.  Yielding the database instance to the test function.
5.  Disconnecting from the database after the tests are complete.

### Running Only MongoDB Tests

If you want to run only the tests for MongoDB, you can specify the test file:

```bash
PYTHONPATH=src pytest tests/test_mongodb.py
```

## 8. Writing New Tests

To add a new test:
1.  Open the relevant test file (e.g., `tests/test_sqlite.py`, `tests/test_postgres.py`, or `tests/test_mysql.py`).
2.  Create a new function that starts with `test_`.
3.  Add the appropriate fixture (`sqlite_db`, `db_connection`) as an argument to your new test function.
4.  Write your test logic using the database object provided by the fixture.
5.  Use `assert` statements to check that the behavior is correct.

**Example for MySQL:**
```python
def test_new_mysql_feature(db_connection):
    # db_connection is a connected MySQLDatabase instance
    
    # 1. Arrange
    db_connection.create("test_users", {"name": "Test", "email": "test@feature.com"})

    # 2. Act
    result = db_connection.read("test_users", {"name": "Test"})

    # 3. Assert
    assert len(result) == 1
    assert result[0]["email"] == "test@feature.com"

## 9. Testing the `RedisDatabase`

To test the `RedisDatabase` implementation, you must have a Redis server running and accessible.

### Prerequisites for Redis Testing

1.  **Running Redis Instance:** Ensure a Redis server is running on `localhost:6379`.
2.  **Connection Details:** The tests will connect to database `0`.

### The `db_instance` Fixture

In `tests/test_redis.py`, the `db_instance` fixture manages the connection. It will automatically connect before each test and flush the database afterward to ensure a clean state.

### Running Only Redis Tests

To run only the tests for Redis, specify the test file:

```bash
PYTHONPATH=src pytest tests/test_redis.py
```
```
