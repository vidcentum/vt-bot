import json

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

