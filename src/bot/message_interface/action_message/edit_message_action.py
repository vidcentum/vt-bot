import json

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
