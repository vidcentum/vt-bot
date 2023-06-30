import json

class VtStreamMessageAction:
    """
    Represents an action to send a message to a stream.
    This class provides functionality to create, serialize, and deserialize
    stream message actions. It allows users to define the stream name,
    topic, and content of the message, and provides methods to convert
    the action to a JSON representation and vice versa.

    Class Methods:
        - to_json(): Converts the VtDirectMessageAction object to a JSON string.
        - from_json(json_str): Creates a VtDirectMessageAction object from a JSON string.

    Attributes:
        - user_id: The ID of the user to whom the message will be sent.
        - message_content: The content or body of the message.

    Example Usage:
        action = VtDirectMessageAction(user_id="123456", message_content="Hello, how are you?")
        action_json = action.to_json()
        new_action = VtDirectMessageAction.from_json(action_json)
    """
    # Initialize the VtStreamMessageAction object with stream name, topic, and content
    def __init__(self, stream_name, topic, content):
        self.stream_name = stream_name
        self.topic = topic
        self.content = content

    def to_json(self):
        # Convert the VtStreamMessageAction object to a JSON string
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
        # Create a VtStreamMessageAction object from a JSON string
        data = json.loads(json_str)
        stream_name = data["input"]["streamName"]
        topic = data["input"]["topic"]
        content = data["input"]["content"]
        return cls(stream_name, topic, content)

    # Return a string representation of the VtStreamMessageAction object
    def __str__(self):
        return f"StreamMessageAction: Stream Name={self.stream_name}, Topic={self.topic}, Content={self.content}"


class VtDirectMessageAction:
    """
        Represents an action to send a direct message to a user.

        This class provides functionality to create, serialize, and deserialize
        direct message actions. It allows users to define the user ID and
        content of the message, and provides methods to convert the action
        to a JSON representation and vice versa.

        Class Methods:
            - to_json(): Converts the VtDirectMessageAction object to a JSON string.
            - from_json(json_str): Creates a VtDirectMessageAction object from a JSON string.

        Attributes:
            - user_id: The ID of the user to whom the message will be sent.
            - message_content: The content or body of the message.

        Example Usage:
            action = VtDirectMessageAction(user_id="123456", message_content="Hello, how are you?")
            action_json = action.to_json()
            new_action = VtDirectMessageAction.from_json(action_json)
        """

    def __init__(self, user_id, message_content):
        # Initialize the VtDirectMessageAction object with user ID and message content
        self.user_id = user_id
        self.message_content = message_content

    def to_json(self):
        # Convert the VtDirectMessageAction object to a JSON string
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
        # Create a VtDirectMessageAction object from a JSON string
        data = json.loads(json_str)
        message_content = data["instrument"]["content"]
        return cls(user_id=None, message_content=message_content)

    def __str__(self):
        # Return a string representation of the VtDirectMessageAction object
        return f"SendMessageAction: User ID={self.user_id}, Message Content={self.message_content}"


class VtEditMessageAction:
    """
        Represents an action to edit a message.

        This class provides functionality to create, serialize, and deserialize
        edit message actions. It allows users to define the message ID and
        the new content of the message, and provides methods to convert the
        action to a JSON representation and vice versa.

        Class Methods:
            - to_json(): Converts the VtEditMessageAction object to a JSON string.
            - from_json(json_str): Creates a VtEditMessageAction object from a JSON string.

        Attributes:
            - message_id: The ID of the message to be edited.
            - new_content: The new content or body of the message.

        Example Usage:
            action = VtEditMessageAction(message_id="123456", new_content="Updated message content.")
            action_json = action.to_json()
            new_action = VtEditMessageAction.from_json(action_json)
        """

    def __init__(self, message_id, new_content):
        # Initialize the VtEditMessageAction object with message ID and new content
        self.message_id = message_id
        self.new_content = new_content

    def to_json(self):
        # Convert the VtEditMessageAction object to a JSON string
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
        # Create a VtEditMessageAction object from a JSON string
        data = json.loads(json_str)
        message_id = data["object"]["messageId"]
        new_content = data["object"]["newContent"]
        return cls(message_id, new_content)

    def __str__(self):
        # Return a string representation of the VtEditMessageAction object
        return f"EditMessageAction: Message ID={self.message_id}, New Content={self.new_content}"


class VtGetMessagesAction:
    """
        Represents an action to retrieve messages from a stream.

        This class provides functionality to create, serialize, and deserialize
        get messages actions. It allows users to define the sender, stream,
        and the number of messages to retrieve, and provides methods to convert
        the action to a JSON representation and vice versa.

        Class Methods:
            - to_json(): Converts the VtGetMessagesAction object to a JSON string.
            - from_json(json_str): Creates a VtGetMessagesAction object from a JSON string.

        Attributes:
            - sender: The sender of the messages to retrieve.
            - stream: The stream from which to retrieve the messages.
            - num_messages: The number of messages to retrieve (default is 100).

        Example Usage:
            action = VtGetMessagesAction(sender="JohnDoe", stream="General", num_messages=50)
            action_json = action.to_json()
            new_action = VtGetMessagesAction.from_json(action_json)
        """
    def __init__(self, sender: str, stream: str, num_messages: int = 100):
        # Initialize the VtGetMessagesAction object with sender, stream, and num_messages
        self.sender = sender
        self.stream = stream
        self.num_messages = num_messages

    def to_json(self):
        # Convert the VtGetMessagesAction object to a JSON string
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
        # Create a VtGetMessagesAction object from a JSON string
        data = json.loads(json_str)
        sender = data["sender"]
        stream = data["stream"]
        num_messages = data.get("numMessages", 100)
        return cls(sender, stream, num_messages)

    def __str__(self):
        # Return a string representation of the VtGetMessagesAction object
        return f"GetMessagesAction: Sender={self.sender}, Stream={self.stream}, Num Messages={self.num_messages}"


class VtGetAllMessagesAction:
    """
        Represents an action to retrieve all messages.

        This class provides functionality to create, serialize, and deserialize
        get all messages actions. It allows users to define the last fetched
        message ID and the number of messages to retrieve, and provides methods
        to convert the action to a JSON representation and vice versa.

        Class Methods:
            - to_json(): Converts the VtGetAllMessagesAction object to a JSON string.
            - from_json(json_str): Creates a VtGetAllMessagesAction object from a JSON string.

        Attributes:
            - last_fetched_message_id: The ID of the last fetched message.
            - num_messages: The number of messages to retrieve (default is 100).

        Example Usage:
            action = VtGetAllMessagesAction(last_fetched_message_id=123456, num_messages=50)
            action_json = action.to_json()
            new_action = VtGetAllMessagesAction.from_json(action_json)
        """
    def __init__(self, last_fetched_message_id: int, num_messages: int = 100):
        # Initialize the VtGetAllMessagesAction object with last fetched message ID and num_messages
        self.last_fetched_message_id = last_fetched_message_id
        self.num_messages = num_messages

    def to_json(self):
        # Convert the VtGetAllMessagesAction object to a JSON string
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
        # Create a VtGetAllMessagesAction object from a JSON string
        data = json.loads(json_str)
        last_fetched_message_id = data["object"]["lastFetchedMessageId"]
        num_messages = data["object"].get("numMessages", 100)
        return cls(last_fetched_message_id, num_messages)

    def __str__(self):
        # Return a string representation of the VtGetAllMessagesAction object
        return f"GetAllMessagesAction: Last Fetched Message ID={self.last_fetched_message_id}, Num Messages={self.num_messages}"

