"""
MySQL backend that skips Django's built-in MySQL version gate.

Use this only for local/legacy environments where MySQL 5.5 compatibility
is required.
"""

from django.db.backends.mysql.base import DatabaseWrapper as MySQLDatabaseWrapper


class DatabaseWrapper(MySQLDatabaseWrapper):
    # MySQL 5.5 has no fractional seconds for datetime/time columns.
    data_types = {
        **MySQLDatabaseWrapper.data_types,
        "DateTimeField": "datetime",
        "TimeField": "time",
        "BooleanField": "bool",
    }

    def check_database_version_supported(self) -> None:
        # Bypass strict minimum version check (Django expects MySQL 8+).
        # This keeps legacy MySQL 5.5 usable for this project environment.
        return None
