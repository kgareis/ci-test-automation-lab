from communication.core import filter_messages


def test_filter_ethernet_messages():
    messages = [
        {"id": 100, "protocol": "ethernet"},
        {"id": 200, "protocol": "legacy"},
        {"id": 300, "protocol": "ethernet"},
    ]

    result = filter_messages(messages, "ethernet")

    assert len(result) == 2
    assert result[0]["id"] == 100
    assert result[1]["id"] == 300


def test_filter_empty_list():
    messages = []

    result = filter_messages(messages, "ethernet")

    assert result == []


def test_filter_unknown_protocol():
    messages = [
        {"id": 100, "protocol": "ethernet"},
    ]

    result = filter_messages(messages, "unknown")

    assert result == []
