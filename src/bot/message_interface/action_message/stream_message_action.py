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
