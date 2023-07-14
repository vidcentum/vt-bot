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
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import logging

logger_ = logging.getLogger('VtContextMinerLogger')

# Mount Google Drive
from google.colab import drive
drive.mount("/content/drive", force_remount=True)

corpus=[]
energy_textfile = '/content/drive/MyDrive/energy_corpus.txt'
with open(energy_textfile, 'r', newline='') as file:
    for line in file:
        # Remove leading/trailing whitespaces and add the sentence to the corpus
        sentence = line.strip()
        if sentence:
            corpus.append(sentence)

# Function to find the closest match
def find_closest_match(new_sentence, corpus):
    # Combine the new sentence and corpus into a single list
    all_sentences = [new_sentence] + corpus

    # Create a TF-IDF vectorizer
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_sentences)

    # Calculate the cosine similarity between the new sentence and each sentence in the database
    similarity_scores = cosine_similarity(vectors[0], vectors[1:])[0]

    # Find the index of the closest match
    closest_match_index = similarity_scores.argmax()

    # Retrieve the closest match and its similarity score
    closest_match = corpus[closest_match_index]
    similarity_score = similarity_scores[closest_match_index]

    return closest_match, similarity_score

# Test the function
new_sentence = "What the sources of renewable energy?"
closest_match, similarity_score = find_closest_match(new_sentence, corpus)
logger_.info("New Sentence:", new_sentence)
logger_.info("Closest Match:", closest_match)
logger_.info("Similarity Score:", similarity_score)
