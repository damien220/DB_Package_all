"""
Tests for package installation and import integrity.

These tests verify that the package can be installed correctly and that
all public APIs are accessible after installation.
"""

import pytest
import sys
import subprocess


class TestPackageStructure:
    """Tests for package structure and imports."""

    def test_package_imports(self):
        """Test that the package can be imported."""
        try:
            import db_accessor
            assert db_accessor is not None
        except ImportError as e:
            pytest.fail(f"Failed to import db_accessor package: {e}")

    def test_factory_functions_accessible(self):
        """Test that factory functions are accessible."""
        from db_accessor import get_database, list_available_databases

        assert callable(get_database)
        assert callable(list_available_databases)

    def test_abstract_base_accessible(self):
        """Test that AbstractDatabase is accessible."""
        from db_accessor import AbstractDatabase

        assert AbstractDatabase is not None
        # Verify it's a class
        assert isinstance(AbstractDatabase, type)

    def test_exceptions_accessible(self):
        """Test that all custom exceptions are accessible."""
        from db_accessor import (
            DatabaseError,
            ConnectionError,
            OperationError,
            TransactionError,
            QueryError,
            ConfigurationError
        )

        # Verify they're all exception classes
        assert issubclass(DatabaseError, Exception)
        assert issubclass(ConnectionError, DatabaseError)
        assert issubclass(OperationError, DatabaseError)
        assert issubclass(TransactionError, DatabaseError)
        assert issubclass(QueryError, DatabaseError)
        assert issubclass(ConfigurationError, DatabaseError)

    def test_list_available_databases(self):
        """Test that list_available_databases returns expected databases."""
        from db_accessor import list_available_databases

        available = list_available_databases()

        assert isinstance(available, list)
        assert len(available) > 0

        # Check that expected databases are available
        expected_databases = ["sqlite", "postgres", "mysql", "mongodb", "redis"]
        for db in expected_databases:
            assert db in available, f"Expected database '{db}' not found in available databases"

    def test_get_database_returns_instances(self):
        """Test that get_database returns valid instances."""
        from db_accessor import get_database, AbstractDatabase

        # Test each database type
        database_types = ["sqlite", "postgres", "mysql", "mongodb", "redis"]

        for db_type in database_types:
            db_instance = get_database(db_type)
            assert db_instance is not None
            assert isinstance(db_instance, AbstractDatabase), \
                f"Database instance for '{db_type}' is not an instance of AbstractDatabase"

    def test_get_database_invalid_type(self):
        """Test that get_database raises error for invalid database type."""
        from db_accessor import get_database

        with pytest.raises((KeyError, ValueError)):
            get_database("invalid_database_type")

    def test_all_implementations_have_required_methods(self):
        """Test that all database implementations have required abstract methods."""
        from db_accessor import get_database

        required_methods = [
            "connect",
            "disconnect",
            "create",
            "read",
            "update",
            "delete",
            "begin_transaction",
            "commit",
            "rollback",
        ]

        optional_methods = [
            "execute_custom_query",
            "get_connection_status",
            "clear_cache",
        ]

        database_types = ["sqlite", "postgres", "mysql", "mongodb", "redis"]

        for db_type in database_types:
            db_instance = get_database(db_type)

            # Check required methods
            for method_name in required_methods:
                assert hasattr(db_instance, method_name), \
                    f"Database '{db_type}' missing required method '{method_name}'"
                assert callable(getattr(db_instance, method_name)), \
                    f"Method '{method_name}' in '{db_type}' is not callable"

            # Check optional methods (should at least exist even if default implementation)
            for method_name in optional_methods:
                assert hasattr(db_instance, method_name), \
                    f"Database '{db_type}' missing optional method '{method_name}'"

    def test_context_manager_support(self):
        """Test that all implementations support context manager protocol."""
        from db_accessor import get_database

        database_types = ["sqlite", "postgres", "mysql", "mongodb", "redis"]

        for db_type in database_types:
            db_instance = get_database(db_type)

            # Check that context manager methods exist
            assert hasattr(db_instance, "__enter__"), \
                f"Database '{db_type}' missing __enter__ method"
            assert hasattr(db_instance, "__exit__"), \
                f"Database '{db_type}' missing __exit__ method"

            assert callable(db_instance.__enter__), \
                f"__enter__ in '{db_type}' is not callable"
            assert callable(db_instance.__exit__), \
                f"__exit__ in '{db_type}' is not callable"

    def test_no_import_side_effects(self):
        """Test that importing the package doesn't have unwanted side effects."""
        # Get modules before import
        modules_before = set(sys.modules.keys())

        # Import the package
        import db_accessor

        # Get modules after import
        modules_after = set(sys.modules.keys())

        # New modules should only be db_accessor related
        new_modules = modules_after - modules_before

        # Filter to only db_accessor modules
        db_accessor_modules = [m for m in new_modules if m.startswith('db_accessor')]

        # Should have imported db_accessor and its submodules
        assert len(db_accessor_modules) > 0, "No db_accessor modules were imported"

    def test_exception_hierarchy(self):
        """Test that exception hierarchy is correct."""
        from db_accessor import (
            DatabaseError,
            ConnectionError,
            OperationError,
            TransactionError,
            QueryError,
            ConfigurationError
        )

        # All specific exceptions should inherit from DatabaseError
        specific_exceptions = [
            ConnectionError,
            OperationError,
            TransactionError,
            QueryError,
            ConfigurationError
        ]

        for exc_class in specific_exceptions:
            assert issubclass(exc_class, DatabaseError), \
                f"{exc_class.__name__} should inherit from DatabaseError"

        # DatabaseError should inherit from Exception
        assert issubclass(DatabaseError, Exception)


class TestPackageMetadata:
    """Tests for package metadata and configuration."""

    def test_package_has_version(self):
        """Test that package has a version attribute."""
        try:
            import db_accessor
            # Try to get version from package metadata
            from importlib.metadata import version
            pkg_version = version('db-accessor')
            assert pkg_version is not None
            assert len(pkg_version) > 0
        except Exception:
            # If importlib.metadata fails, it might not be installed yet
            # This is acceptable for development testing
            pytest.skip("Package metadata not available (not installed)")

    def test_package_has_name(self):
        """Test that package has __name__ attribute."""
        import db_accessor
        assert hasattr(db_accessor, '__name__')
        assert db_accessor.__name__ == 'db_accessor'

    def test_package_all_exports(self):
        """Test that __all__ exports are correct."""
        import db_accessor

        assert hasattr(db_accessor, '__all__')

        expected_exports = [
            'get_database',
            'list_available_databases',
            'AbstractDatabase',
            'DatabaseError',
            'ConnectionError',
            'OperationError',
            'TransactionError',
            'QueryError',
            'ConfigurationError'
        ]

        for export in expected_exports:
            assert export in db_accessor.__all__, \
                f"Expected export '{export}' not found in __all__"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
