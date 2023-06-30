import json

class StreamMessageAction:
    def __init__(self, stream_name, topic, content):
        self.stream_name = stream_name
        self.topic = topic
        self.content = content

    def to_json(self):
        action_dict = {
            "@context": "https://schema.org",
            "@type": "StreamMessageAction",
            "name": "Stream Message Action",
            "description": "Send a message to a stream",
            "input": {
                "@type": "Message",
                "streamName": self.stream_name,
                "topic": self.topic,
                "content": self.content
            }
        }
        return json.dumps(action_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        stream_name = data["input"]["streamName"]
        topic = data["input"]["topic"]
        content = data["input"]["content"]
        return cls(stream_name, topic, content)

    def __str__(self):
        return f"StreamMessageAction: Stream Name={self.stream_name}, Topic={self.topic}, Content={self.content}"


class DirectMessageAction:
    def __init__(self, user_id, message_content):
        self.user_id = user_id
        self.message_content = message_content

    def to_json(self):
        action_dict = {
            "@context": "https://schema.org",
            "@type": "SendMessageAction",
            "agent": {
                "@type": "Person",
                "name": "Sender Name"
            },
            "recipient": {
                "@type": "Person",
                "name": "Recipient Name"
            },
            "instrument": {
                "@type": "DigitalDocument",
                "content": self.message_content
            }
        }
        return json.dumps(action_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        message_content = data["instrument"]["content"]
        return cls(user_id=None, message_content=message_content)

    def __str__(self):
        return f"SendMessageAction: User ID={self.user_id}, Message Content={self.message_content}"


class EditMessageAction:
    def __init__(self, message_id, new_content):
        self.message_id = message_id
        self.new_content = new_content

    def to_json(self):
        action_dict = {
            "@context": "https://schema.org",
            "@type": "EditAction",
            "name": "Edit Message Action",
            "description": "Edit a message",
            "object": {
                "@type": "Message",
                "messageId": self.message_id,
                "newContent": self.new_content
            }
        }
        return json.dumps(action_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        message_id = data["object"]["messageId"]
        new_content = data["object"]["newContent"]
        return cls(message_id, new_content)

    def __str__(self):
        return f"EditMessageAction: Message ID={self.message_id}, New Content={self.new_content}"


class GetMessagesAction:
    def __init__(self, sender: str, stream: str, num_messages: int = 100):
        self.sender = sender
        self.stream = stream
        self.num_messages = num_messages

    def to_json(self):
        action_dict = {
            "@context": "https://schema.org",
            "@type": "GetMessagesAction",
            "sender": self.sender,
            "stream": self.stream,
            "numMessages": self.num_messages
        }
        return json.dumps(action_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        sender = data["sender"]
        stream = data["stream"]
        num_messages = data.get("numMessages", 100)
        return cls(sender, stream, num_messages)

    def __str__(self):
        return f"GetMessagesAction: Sender={self.sender}, Stream={self.stream}, Num Messages={self.num_messages}"


class GetAllMessagesAction:
    def __init__(self, last_fetched_message_id: int, num_messages: int = 100):
        self.last_fetched_message_id = last_fetched_message_id
        self.num_messages = num_messages

    def to_json(self):
        action_dict = {
            "@context": "https://schema.org",
            "@type": "Action",
            "name": "GetAllMessagesAction",
            "description": "Get all messages",
            "object": {
                "@type": "Message",
                "lastFetchedMessageId": self.last_fetched_message_id,
                "numMessages": self.num_messages
            }
        }
        return json.dumps(action_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        last_fetched_message_id = data["object"]["lastFetchedMessageId"]
        num_messages = data["object"].get("numMessages", 100)
        return cls(last_fetched_message_id, num_messages)

    def __str__(self):
        return f"GetAllMessagesAction: Last Fetched Message ID={self.last_fetched_message_id}, Num Messages={self.num_messages}"

