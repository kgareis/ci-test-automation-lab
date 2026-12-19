import os
import sqlite3
import sys


DATABASE_PATH = os.path.join("runtime", "test_messages.db")

EXPECTED_MESSAGES = [
    {"id": 100, "protocol": "ethernet"},
    {"id": 200, "protocol": "legacy"},
    {"id": 300, "protocol": "ethernet"},
]


def validate_test_environment():
    errors = []

    if not os.path.exists(DATABASE_PATH):
        print("Validation failed: database file does not exist:", DATABASE_PATH)
        return 1

    print("Database file exists:", DATABASE_PATH)

    try:
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        print("Database connection established.")
    except sqlite3.Error as error:
        print("Validation failed: could not connect to the database:", error)
        return 1

    cursor.execute("PRAGMA table_info(messages)")
    columns = cursor.fetchall()

    if not columns:
        errors.append("messages table is missing")
    else:
        column_map = {}

        for column in columns:
            column_map[column[1]] = column

        id_column = column_map.get("id")
        protocol_column = column_map.get("protocol")

        if id_column is None:
            errors.append("messages.id column is missing")
        else:
            if id_column[2].upper() != "INTEGER":
                errors.append("messages.id must be INTEGER")
            if id_column[5] != 1:
                errors.append("messages.id must be the primary key")

        if protocol_column is None:
            errors.append("messages.protocol column is missing")
        else:
            if protocol_column[2].upper() != "TEXT":
                errors.append("messages.protocol must be TEXT")
            if protocol_column[3] != 1:
                errors.append("messages.protocol must be NOT NULL")

        if not errors:
            print("messages table schema is valid.")

    if not errors:
        cursor.execute("SELECT id, protocol FROM messages ORDER BY id")
        rows = cursor.fetchall()
        stored_messages = []

        for row in rows:
            stored_messages.append({"id": row[0], "protocol": row[1]})

        for expected_message in EXPECTED_MESSAGES:
            if expected_message not in stored_messages:
                errors.append(
                    "missing initial message id={0}, protocol={1}".format(
                        expected_message["id"],
                        expected_message["protocol"],
                    )
                )

        if not errors:
            print("All expected initial test messages exist.")

    connection.close()

    if errors:
        print("Validation failed:")
        for error in errors:
            print(" ", error)
        return 1

    print("Test environment validation succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(validate_test_environment())
