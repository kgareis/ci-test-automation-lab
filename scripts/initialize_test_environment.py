import os
import sqlite3


DATABASE_PATH = os.path.join("runtime", "test_messages.db")

INITIAL_MESSAGES = [
    {"id": 100, "protocol": "ethernet"},
    {"id": 200, "protocol": "legacy"},
    {"id": 300, "protocol": "ethernet"},
]


def initialize_test_environment():
    runtime_directory = os.path.dirname(DATABASE_PATH)
    os.makedirs(runtime_directory, exist_ok=True)

    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE messages (
            id INTEGER PRIMARY KEY,
            protocol TEXT NOT NULL
        )
        """
    )

    for message in INITIAL_MESSAGES:
        cursor.execute(
            "INSERT INTO messages (id, protocol) VALUES (?, ?)",
            (message["id"], message["protocol"]),
        )

    connection.commit()
    connection.close()

    print("Initialized test database:", DATABASE_PATH)
    print("Created table: messages")
    print("Inserted initial messages:")

    for message in INITIAL_MESSAGES:
        print("  id={0}, protocol={1}".format(message["id"], message["protocol"]))


if __name__ == "__main__":
    initialize_test_environment()
