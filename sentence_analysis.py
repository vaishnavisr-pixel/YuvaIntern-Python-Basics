
import re
from collections import Counter

# Function to analyze a sentence
def analyze_sentence(sentence):

    # Convert sentence into lowercase words
    words = re.findall(r"\b[a-zA-Z0-9']+\b", sentence.lower())

    # Count total words
    word_count = len(words)

    # Find the longest word
    if words:
        longest_word = max(words, key=len)
    else:
        longest_word = "No words found"

    # Count frequency of each word
    word_frequency = Counter(words)

    # Return all results
    return word_count, longest_word, dict(word_frequency)


# Example sentence
sentence = "Python is easy and Python is powerful"

# Call the function
count, longest, frequency = analyze_sentence(sentence)

# Display results
print("===== SENTENCE ANALYSIS =====")
print("Sentence:", sentence)
print("Total number of words:", count)
print("Longest word:", longest)
print("Word frequency:")

for word, times in frequency.items():
    print(word, ":", times)
