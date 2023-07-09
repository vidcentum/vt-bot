import json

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
