import json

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
