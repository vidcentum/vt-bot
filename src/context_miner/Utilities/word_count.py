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
import string
import logging
from nltk.corpus import stopwords

logger_ = logging.getLogger('VtCorpusLogger')

def get_word_counts(file_path):
    sentences = []

    with open(file_path, "r") as file:
        # Read the contents of the file
        lines = file.readlines()
        # Split the contents into sentences based on each line, removing question marks and full stops
        sentences = [line.strip().translate(str.maketrans("", "", string.punctuation)) for line in lines]

    word_counts = {}
    # Get the stopwords
    stopwords_set = set(stopwords.words('english'))

    # Count the occurrences of each word
    for sentence in sentences:
        words = sentence.split()
        for word in words:
            word = word.lower()  # Convert to lowercase for case-insensitive comparison
            if word not in stopwords_set:
                if word in word_counts:
                    word_counts[word] += 1
                else:
                    word_counts[word] = 1


    # Sort the word counts in descending order based on the word count
    sorted_word_counts = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)

    return sorted_word_counts

#Get the sorted word counts
sorted_word_counts = get_word_counts("energy_corpus.txt")

# Write the sorted word counts to a file
output_file_path = "../Data/word_counts.txt"
with open(output_file_path, "w") as output_file:
    for word, count in sorted_word_counts:
        output_file.write(f"Word: {word}\tCount: {count}\n")

logger_.info("Word counts have been written to the file:", output_file_path)