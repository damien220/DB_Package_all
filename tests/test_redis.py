import pytest
from src.db_accessor.non_relational.redis.implementation import RedisDatabase

# This fixture will be used to get a database instance
@pytest.fixture
def db_instance():
    db = RedisDatabase()
    # Please ensure you have a local Redis server running
    # for these tests to pass.
    connection_details = {
        "host": "localhost",
        "port": 6379,
        "db": 0
    }
    db.connect(connection_details)
    yield db
    # Clean up the database after tests
    db.client.flushdb()
    db.disconnect()

def test_connection(db_instance):
    """Tests the connection to the database."""
    assert db_instance.get_connection_status() == "connected"

def test_create_and_read(db_instance):
    """Tests creating and reading a value."""
    collection = "users"
    user_data = {"id": "1", "name": "Alice", "email": "alice@example.com"}
    
    # Create
    db_instance.create(collection, user_data)

    # Read
    read_data = db_instance.read(collection, {"id": "1"})
    assert read_data["name"] == "Alice"

def test_update(db_instance):
    """Tests updating a value."""
    collection = "users"
    user_data = {"id": "2", "name": "Bob", "email": "bob@example.com"}
    db_instance.create(collection, user_data)

    # Update
    updated_data = {"id": "2", "name": "Robert", "email": "robert@example.com"}
    db_instance.update(collection, {"id": "2"}, updated_data)
    
    # Verify update
    read_data = db_instance.read(collection, {"id": "2"})
    assert read_data["name"] == "Robert"

def test_delete(db_instance):
    """Tests deleting a value."""
    collection = "users"
    user_data = {"id": "3", "name": "Charlie", "email": "charlie@example.com"}
    db_instance.create(collection, user_data)

    # Delete
    db_instance.delete(collection, {"id": "3"})

    # Verify delete
    read_data = db_instance.read(collection, {"id": "3"})
    assert read_data is None

def test_custom_query_pipeline(db_instance):
    """Tests a custom query pipeline."""
    db_instance.create("users", {"id": "4", "name": "David"})
    db_instance.create("products", {"id": "1", "name": "Laptop"})

    pipeline_details = {
        "pipeline": [
            {"command": "get", "args": ["users:4"]},
            {"command": "get", "args": ["products:1"]}
        ]
    }
    results = db_instance.execute_custom_query(pipeline_details)
    assert len(results) == 2
    assert 'David' in results[0]
    assert 'Laptop' in results[1]
