"""
# /*==========================LICENSE NOTICE==========================*/
# /*
# * Copyright (c) 2023 Vidcentum. India.
# * License: MIT. Refer to LICENSE file of the software package.
# * Email: support@vidcentum.com
# * Website: https://vidcentum.com
# */
# /* MIT License
#
#  Copyright (c) 2023 Vidcentum
#
#  Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
#
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.

#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# */
# /*========================END LICENSE NOTICE========================*/
"""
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
