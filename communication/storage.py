import sqlite3


def store_message(database_path, message):
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO messages (id, protocol) VALUES (?, ?)",
        (message["id"], message["protocol"]),
    )

    connection.commit()
    connection.close()


def read_messages(database_path):
    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    cursor.execute("SELECT id, protocol FROM messages ORDER BY id")
    rows = cursor.fetchall()
    connection.close()

    messages = []

    for row in rows:
        message = {
            "id": row[0],
            "protocol": row[1],
        }
        messages.append(message)

    return messages
