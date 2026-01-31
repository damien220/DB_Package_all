import pytest
from db_accessor.relational.mysql.implementation import MySQLDatabase

@pytest.fixture(scope="module")
def db_connection():
    """
    Pytest fixture to set up and tear down the database connection.
    """
    db = MySQLDatabase()
    connection_details = {
        "database": "testdb",
        "user": "testuser",
        "password": "testpassword",
        "host": "localhost",
        "port": "3306"
    }
    try:
        db.connect(connection_details)
        # Setup: Create a test table
        db.execute_custom_query("""
            CREATE TABLE IF NOT EXISTS test_users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL
            )
        """)
        db.connection.commit()
        yield db
    except Exception as e:
        pytest.fail(f"Failed to connect to the database: {e}")
    finally:
        # Teardown: Drop the test table and disconnect
        if db.connection:
            db.execute_custom_query("DROP TABLE IF EXISTS test_users")
            db.connection.commit()
            db.disconnect()

@pytest.fixture(autouse=True)
def cleanup(db_connection):
    """
    Cleans up the test_users table before each test.
    """
    db_connection.execute_custom_query("DELETE FROM test_users")
    db_connection.connection.commit()
    db_connection.clear_cache()

def test_connection_status(db_connection):
    """
    Tests the get_connection_status method.
    """
    assert db_connection.get_connection_status() == "connected"

def test_create_and_read(db_connection):
    """
    Tests the create and read methods.
    """
    # Create a new user
    user_data = {"name": "Alice", "email": "alice@example.com"}
    user_id = db_connection.create("test_users", user_data)
    assert user_id is not None

    # Read the user back
    read_users = db_connection.read("test_users", {"name": "Alice"})
    assert len(read_users) == 1
    assert read_users[0]["name"] == "Alice"
    assert read_users[0]["email"] == "alice@example.com"

def test_update(db_connection):
    """
    Tests the update method.
    """
    # Create a user to update
    user_data = {"name": "Bob", "email": "bob@example.com"}
    db_connection.create("test_users", user_data)

    # Update the user's email
    update_data = {"email": "bob_new@example.com"}
    updated_rows = db_connection.update("test_users", {"name": "Bob"}, update_data)
    assert updated_rows == 1

    # Verify the update
    read_users = db_connection.read("test_users", {"name": "Bob"})
    assert len(read_users) == 1
    assert read_users[0]["email"] == "bob_new@example.com"

def test_delete(db_connection):
    """
    Tests the delete method.
    """
    # Create a user to delete
    user_data = {"name": "Charlie", "email": "charlie@example.com"}
    db_connection.create("test_users", user_data)

    # Delete the user
    deleted_rows = db_connection.delete("test_users", {"name": "Charlie"})
    assert deleted_rows == 1

    # Verify the deletion
    read_users = db_connection.read("test_users", {"name": "Charlie"})
    assert len(read_users) == 0

def test_transaction(db_connection):
    """
    Tests transaction management.
    """
    db_connection.begin_transaction()
    db_connection.create("test_users", {"name": "David", "email": "david@example.com"})
    db_connection.rollback()

    # Verify that the user was not created
    read_users = db_connection.read("test_users", {"name": "David"})
    assert len(read_users) == 0

    db_connection.begin_transaction()
    db_connection.create("test_users", {"name": "Eve", "email": "eve@example.com"})
    db_connection.commit()

    # Verify that the user was created
    read_users = db_connection.read("test_users", {"name": "Eve"})
    assert len(read_users) == 1

def test_custom_query(db_connection):
    """
    Tests the execute_custom_query method.
    """
    db_connection.create("test_users", {"name": "Frank", "email": "frank@example.com"})
    result = db_connection.execute_custom_query("SELECT * FROM test_users WHERE name = %s", ("Frank",))
    assert len(result) == 1
    assert result[0]["name"] == "Frank"

def test_logging(db_connection):
    """
    Tests the logging mechanism.
    """
    db_connection.create("test_users", {"name": "Grace", "email": "grace@example.com"})
    logs = db_connection.execute_custom_query("SELECT * FROM operations_log WHERE table_name = 'test_users'")
    assert len(logs) > 0
    assert logs[-1]["operation"] == "create"
    assert "'name': 'Grace'" in logs[-1]["data"]
