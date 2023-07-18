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
import csv
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
import spacy
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Mount Google Drive
from google.colab import drive
drive.mount("/content/drive", force_remount=True)

# Load the spaCy English model
nlp = spacy.load('en_core_web_sm')

# Define the function to extract and tag keywords
def extract_keywords(question):
    tokens = word_tokenize(question.lower())
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in tokens if token not in stop_words]
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in filtered_tokens]

    # Tag tokens with POS using spaCy
    doc = nlp(' '.join(lemmatized_tokens))
    tagged_tokens = [(token.text, token.pos_) for token in doc]

    allowed_tags = ['NOUN', 'PROPN', 'VERB', 'ADJ', 'ADV']
    tag_mapping = {
        'NOUN': 'Noun',
        'PROPN': 'Proper noun',
        'VERB': 'Verb',
        'ADJ': 'Adjective',
        'ADV': 'Adverb'
    }

    keywords = [(token[0], tag_mapping[token[1]]) for token in tagged_tokens if token[1] in allowed_tags]
    return keywords

# Read the energy corpus text file from the drive and store each question in the corpus array
corpus=[]
energy_textfile = '/content/drive/MyDrive/energy_questions.txt'
with open(energy_textfile, 'r', newline='') as file:
    for line in file:
        # Remove leading/trailing whitespaces and add the sentence to the corpus
        sentence = line.strip()
        if sentence:
            corpus.append(sentence)

# Create a CSV file and write the tagged keywords to it
csv_file = '/content/drive/MyDrive/testlabel.csv'

with open(csv_file, 'w', newline='') as file:
    writer = csv.writer(file)

    num_keyword_cols = 12

    header = ['Question'] + [f'Keyword {i + 1}' for i in range(num_keyword_cols)]
    writer.writerow(header)

    for question in corpus:
        keywords = extract_keywords(question)
        keyword_col = [keyword[0] + ', ' + keyword[1] for keyword in keywords]
        row = [question] + keyword_col
        writer.writerow(row)
