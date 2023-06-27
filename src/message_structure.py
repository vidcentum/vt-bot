import json

class Context:
    def __init__(self, persons, places, things):
        self.persons = persons
        self.places = places
        self.things = things

    def to_json(self):
        return json.dumps(self.__dict__)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(data['persons'], data['places'], data['things'])

    def __str__(self):
        return f"Context: {self.persons}, {self.places}, {self.things}"


class ModelContext:
    def __init__(self, timestamp, sender_email, sender_full_name, content, context, inference_engine_response):
        self.timestamp = timestamp
        self.sender_email = sender_email
        self.sender_full_name = sender_full_name
        self.content = content
        self.context = context
        self.inference_engine_response = inference_engine_response

    def to_json(self):
        return json.dumps(self.__dict__)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        context = Context.from_json(json.dumps(data['context']))
        return cls(data['timestamp'], data['sender_email'], data['sender_full_name'], data['content'],
                   context, data['inference_engine_response'])

    def __str__(self):
        return f"ModelContext: {self.timestamp}, {self.sender_email}, {self.sender_full_name}, {self.content}, {self.context}, {self.inference_engine_response}"


# Create a new instance of the ModelContext class
timestamp = 1233
sender_email = "meghana00190@gmail.com"
sender_full_name = "Meghana2"
content = "How do I reduce the power consumption of my fridge?"
persons = ["Alice", "Bob"]
places = ["kitchen", "living room"]
things = ["fridge", "lightbulb"]
inference_engine_response = "Keep the fridge door closed"

context = Context(persons, places, things)

model_context = ModelContext(timestamp, sender_email, sender_full_name, content, context, inference_engine_response)

# Get the JSON representation of the model context
json_data = model_context.to_json()
print(json_data)

# Create a new instance of the ModelContext class from JSON
new_model_context = ModelContext.from_json(json_data)
print(new_model_context)
