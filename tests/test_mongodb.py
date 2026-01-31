import pytest
from src.db_accessor.non_relational.mongodb.implementation import MongoDBDatabase

# This fixture will be used to get a database instance
@pytest.fixture
def db_instance():
    db = MongoDBDatabase()
    # Please ensure you have a local MongoDB server running
    # for these tests to pass.
    connection_details = {
        "host": "localhost",
        "port": 27017,
        "database": "test_db"
    }
    db.connect(connection_details)
    yield db
    db.disconnect()
    # Clean up the database after tests
    db.client.drop_database("test_db")

def test_connection(db_instance):
    """Tests the connection to the database."""
    assert db_instance.get_connection_status() == "connected"

def test_create_and_read(db_instance):
    """Tests creating and reading a document."""
    collection = "users"
    user_data = {"name": "Alice", "email": "alice@example.com"}
    
    # Create
    user_id = db_instance.create(collection, user_data)
    assert user_id is not None

    # Read
    read_data = db_instance.read(collection, {"_id": user_id})
    assert len(read_data) == 1
    assert read_data[0]["name"] == "Alice"

def test_update(db_instance):
    """Tests updating a document."""
    collection = "users"
    user_data = {"name": "Bob", "email": "bob@example.com"}
    user_id = db_instance.create(collection, user_data)

    # Update
    db_instance.update(collection, {"_id": user_id}, {"name": "Robert"})
    
    # Verify update
    read_data = db_instance.read(collection, {"_id": user_id})
    assert read_data[0]["name"] == "Robert"

def test_delete(db_instance):
    """Tests deleting a document."""
    collection = "users"
    user_data = {"name": "Charlie", "email": "charlie@example.com"}
    user_id = db_instance.create(collection, user_data)

    # Delete
    db_instance.delete(collection, {"_id": user_id})

    # Verify delete
    read_data = db_instance.read(collection, {"_id": user_id})
    assert len(read_data) == 0

def test_custom_query(db_instance):
    """Tests the custom query execution."""
    collection = "products"
    db_instance.create(collection, {"name": "Laptop", "price": 1200})
    db_instance.create(collection, {"name": "Mouse", "price": 50})

    # Custom query
    query_details = {
        "collection": collection,
        "query": {"price": {"$gt": 100}},
        "type": "find"
    }
    results = db_instance.execute_custom_query(query_details)
    assert len(results) == 1
    assert results[0]["name"] == "Laptop"

def test_caching(db_instance):
    """Tests the in-memory caching."""
    collection = "users"
    user_data = {"name": "CachedUser", "email": "cache@example.com"}
    user_id = db_instance.create(collection, user_data)

    # First read (should not be cached)
    db_instance.read(collection, {"_id": user_id}, use_cache=True)
    assert len(db_instance.cache) == 1
    
    # Second read (should be cached)
    db_instance.read(collection, {"_id": user_id}, use_cache=True)
    # Check log for cache hit
    assert "CACHE READ" in [log["operation"] for log in db_instance.operation_log]
    db_instance.clear_cache()
    assert len(db_instance.cache) == 0