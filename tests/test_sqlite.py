import pytest

class TestSqliteDatabase:
    """
    Tests for the SqliteDatabase implementation.
    These tests use the `sqlite_db` fixture which provides a clean,
    in-memory database for each test.
    """

    def test_create_and_read(self, sqlite_db):
        """Test creating a record and then reading it."""
        user_data = {"name": "John Doe", "email": "john.doe@example.com"}
        
        # Create
        sqlite_db.create("users", user_data)
        
        # Read
        result = sqlite_db.read("users", {"name": "John Doe"})
        
        assert len(result) == 1
        assert result[0]["name"] == user_data["name"]
        assert result[0]["email"] == user_data["email"]

    def test_update(self, sqlite_db):
        """Test updating an existing record."""
        user_data = {"name": "Jane Doe", "email": "jane.doe@example.com"}
        sqlite_db.create("users", user_data)
        
        # Update
        new_email = "jane.doe.updated@example.com"
        sqlite_db.update("users", {"name": "Jane Doe"}, {"email": new_email})
        
        # Read
        result = sqlite_db.read("users", {"name": "Jane Doe"})
        
        assert len(result) == 1
        assert result[0]["email"] == new_email

    def test_delete(self, sqlite_db):
        """Test deleting a record."""
        user_data = {"name": "Sam Smith", "email": "sam.smith@example.com"}
        sqlite_db.create("users", user_data)
        
        # Delete
        sqlite_db.delete("users", {"name": "Sam Smith"})
        
        # Read
        result = sqlite_db.read("users", {"name": "Sam Smith"})
        
        assert len(result) == 0

    def test_read_all(self, sqlite_db):
        """Test reading all records when the query is empty."""
        users = [
            {"name": "Alice", "email": "alice@example.com"},
            {"name": "Bob", "email": "bob@example.com"}
        ]
        for user in users:
            sqlite_db.create("users", user)
            
        # Read with empty query
        all_users = sqlite_db.read("users", {})
        
        assert len(all_users) == 2

    def test_transaction_commit(self, sqlite_db):
        """Test a successful transaction commit."""
        try:
            sqlite_db.begin_transaction()
            sqlite_db.create("users", {"name": "Test User 1", "email": "test1@example.com"})
            sqlite_db.create("users", {"name": "Test User 2", "email": "test2@example.com"})
            sqlite_db.commit()
        except Exception:
            sqlite_db.rollback()
            pytest.fail("Transaction failed unexpectedly.")
            
        result = sqlite_db.read("users", {})
        assert len(result) == 2

    def test_transaction_rollback(self, sqlite_db):
        """Test a transaction rollback."""
        # This test will try to insert a user with a non-unique email, causing an error
        sqlite_db.create("users", {"name": "Existing User", "email": "unique@example.com"})
        sqlite_db.commit()  # Explicitly commit the setup record

        try:
            sqlite_db.begin_transaction()
            sqlite_db.create("users", {"name": "New User", "email": "another@example.com"})
            # This should fail because the email is not unique
            sqlite_db.create("users", {"name": "Duplicate User", "email": "unique@example.com"})
            sqlite_db.commit()
        except Exception:
            sqlite_db.rollback()
            
        # After rollback, only the "Existing User" should be in the database
        result = sqlite_db.read("users", {})
        assert len(result) == 1
        assert result[0]["name"] == "Existing User"
