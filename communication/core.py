def filter_messages(messages, protocol):
    result = []

    for message in messages:
        if message["protocol"] == protocol:
            result.append(message)

    return result
