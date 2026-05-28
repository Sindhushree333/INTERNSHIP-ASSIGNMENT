# NLP Mini App - Keyword Extractor

from collections import Counter
import string

# Sample text
text = """
Artificial Intelligence and Machine Learning are transforming technology.
Machine Learning helps computers learn from data.
Artificial Intelligence is widely used in healthcare and education.
"""

# Convert to lowercase
text = text.lower()

# Remove punctuation
text = text.translate(str.maketrans('', '', string.punctuation))

# Split words
words = text.split()

# Stopwords
stopwords = ["and", "are", "is", "in", "from", "the"]

# Remove stopwords
filtered_words = [word for word in words if word not in stopwords]

# Count word frequency
word_count = Counter(filtered_words)

# Top keywords
top_keywords = word_count.most_common(5)

print("===== TOP KEYWORDS =====")

for word, count in top_keywords:
    print(word, ":", count)