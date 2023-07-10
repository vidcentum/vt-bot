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
from transformers import AutoModelForSequenceClassification, AutoTokenizer


def load_model(model_name):
    try:
        # Load the tokenizer
        tokenizer = AutoTokenizer.from_pretrained(model_name)

        # Instantiate the model
        model = AutoModelForSequenceClassification.from_pretrained(model_name)

        return tokenizer, model
    except Exception as e:
        raise ValueError(f"Failed to load model: {str(e)}")


def predict_sentence(sentences, tokenizers, models):
    # Tokenize the input sentence
    inputs = tokenizers(sentences, return_tensors="pt")

    # Forward pass through the model
    outputs = models(**inputs)

    # Get the predicted label
    predicted_label = outputs.logits.argmax().item()
    # Return the predicted label
    return predicted_label


if __name__ == "__main__":
    model_name = "distilbert-base-uncased"

    # Load the model
    tokenizer, model = load_model(model_name)

    # Configure logging
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    logger = logging.getLogger()

    # Example corpus
    corpus = [
        "At what time did energy consumption peak today?",
        "At what time did energy consumption peak this week?",
        "At what time did energy consumption peak this month?",
        # Add more sentences from the corpus as needed
    ]

    # Predict labels for each sentence in the corpus
    for sentence in corpus:
        predicted_label = predict_sentence(sentence, tokenizer, model)
        logger.info(f"Sentence: {sentence}")
        logger.info(f"Predicted label: {predicted_label}")
        logger.info("---")
