import json

class VtEnergyConsumptionDetails:
    """
    Represents energy consumption details.

    This class provides functionality to create, serialize, and deserialize
    energy consumption details. It allows users to define the consumption type,
    the amount of energy consumed, and the timestamp of the consumption.
    It also provides methods to convert the details to a JSON representation and vice versa.

    Class Methods:
        - to_json(): Converts the EnergyConsumptionDetails object to a JSON string.
        - from_json(json_str): Creates an EnergyConsumptionDetails object from a JSON string.

    Attributes:
        - consumption_type: The type of energy consumption (e.g., electricity, gas).
        - consumption_amount: The amount of energy consumed.
        - timestamp: The timestamp of the consumption.

    Example Usage:
        details = EnergyConsumptionDetails(consumption_type="electricity", consumption_amount=100, timestamp="2023-06-30T10:00:00Z")
        details_json = details.to_json()
        new_details = EnergyConsumptionDetails.from_json(details_json)
    """

    def __init__(self, consumption_type, consumption_amount, timestamp):
        # Initialize the EnergyConsumptionDetails object with consumption type, amount, and timestamp
        self.consumption_type = consumption_type
        self.consumption_amount = consumption_amount
        self.timestamp = timestamp

    def to_json(self):
        # Convert the EnergyConsumptionDetails object to a JSON string
        details_dict = {
            "@context": "https://schema.org",
            "@type": "EnergyConsumption",
            "consumptionType": self.consumption_type,
            "consumptionAmount": self.consumption_amount,
            "timestamp": self.timestamp
        }
        return json.dumps(details_dict, indent=2)

    @classmethod
    def from_json(cls, json_str):
        # Create an EnergyConsumptionDetails object from a JSON string
        data = json.loads(json_str)
        consumption_type = data["consumptionType"]
        consumption_amount = data["consumptionAmount"]
        timestamp = data["timestamp"]
        return cls(consumption_type, consumption_amount, timestamp)

    def __str__(self):
        # Return a string representation of the EnergyConsumptionDetails object
        return f"EnergyConsumptionDetails: Type={self.consumption_type}, Amount={self.consumption_amount}, Timestamp={self.timestamp}"
