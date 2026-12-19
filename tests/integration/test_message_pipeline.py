import os
import shutil

from communication.core import filter_messages
from communication.storage import read_messages, store_message


INITIALIZED_DATABASE = os.path.join("runtime", "test_messages.db")


def copy_initialized_database(destination_directory):
    destination_path = os.path.join(destination_directory, "test_messages.db")
    shutil.copy(INITIALIZED_DATABASE, destination_path)
    return destination_path


def test_store_and_retrieve_messages(tmp_path):
    database_path = copy_initialized_database(str(tmp_path))
    new_message = {"id": 400, "protocol": "ethernet"}

    store_message(database_path, new_message)
    messages = read_messages(database_path)

    assert new_message in messages
    assert len(messages) == 4


def test_read_and_filter_ethernet_messages(tmp_path):
    database_path = copy_initialized_database(str(tmp_path))

    messages = read_messages(database_path)
    result = filter_messages(messages, "ethernet")

    assert len(result) == 2
    assert result[0]["id"] == 100
    assert result[1]["id"] == 300


def test_filter_unknown_protocol_from_database(tmp_path):
    database_path = copy_initialized_database(str(tmp_path))

    messages = read_messages(database_path)
    result = filter_messages(messages, "unknown")

    assert result == []
