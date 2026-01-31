import pytest
from db_accessor import get_database

@pytest.fixture(scope="function")
def sqlite_db():
    """
    Fixture to provide a clean, in-memory SQLite database instance for each test function.
    """
    db = get_database("sqlite")
    connection_params = {"file": ":memory:"}
    db.connect(connection_params)
    
    with db:
        # Setup: Create a standard 'users' table for testing
        schema = """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );
        """
        db.execute_script(schema)
        yield db
        # Teardown (disconnect) is automatically handled by the __exit__ of the 'db' context manager.
