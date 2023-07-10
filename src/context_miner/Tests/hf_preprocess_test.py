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

import logging
import torch
import torch.nn.functional as F
from transformers import pipeline
from transformers import AutoModelForSequenceClassification,AutoTokenizer

logger_ = logging.getLogger('vtContextLogger')

# Initialize the zero-shot classification pipeline
model_name = "facebook/bart-large-mnli"
model = AutoModelForSequenceClassification.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)
classifier = pipeline("zero-shot-classification",model=model, tokenizer=tokenizer)

# Define the sequence to classify
sequence_to_classify = "What is the potential of wind energy to meet our company's electricity needs?"

# Define the candidate labels
labels = ['wind energy','solar energy', 'electric energy']

# Log the classification request
logger_.info("Performing zero-shot classification...")

# Perform the classification
result = classifier(sequence_to_classify, labels)

# Log the classification result
logger_.info("Classification result:")
logger_.info("Sequence: %s", sequence_to_classify)
logger_.info("Labels: %s", labels)
logger_.info("Scores: %s", result['scores'])
logger_.info("Classifications: %s", result['labels'])


#Pre-processing data

encoded_input = tokenizer(sequence_to_classify)
decoded_string = tokenizer.decode(encoded_input['input_ids'])

# Log the pre-processing result
logger_.info("Pre-processing result:")
logger_.info("Encoded input: %s", encoded_input)
logger_.info("Decoded string: %s", decoded_string)

#Using pytorch

batch_sentences = ["What is the average electricity consumption of our company?",
                   "What is the potential of wind energy to meet our company's electricity needs?"]

res = classifier(batch_sentences,labels)
encoded_input_batch = tokenizer(batch_sentences, padding=True, truncation=True, max_length=512, return_tensors="pt")

# Log the PyTorch result
logger_.info("PyTorch result:")
logger_.info("Classifications: %s", res)

#Inference with pytorch

with torch.no_grad():
    outputs = model(**encoded_input_batch)
    predictions = F.softmax(outputs.logits, dim=1)
    label = torch.argmax(predictions,dim=1)

# Log the inference result
logger_.info("Inference result:")
logger_.info("Outputs: %s", outputs)
logger_.info("Predictions: %s", predictions)
logger_.info("Label: %s", label)

#To save a tokenizer/model
save_directory = "saved"
tokenizer.save_pretrained(save_directory)
model.save_pretrained(save_directory)

#To load this again
tok = AutoTokenizer.from_pretrained(save_directory)
mod = AutoModelForSequenceClassification.from_pretrained(save_directory)





