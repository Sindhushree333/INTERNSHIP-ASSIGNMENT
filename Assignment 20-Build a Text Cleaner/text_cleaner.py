# Build a Text Cleaner

import string

# List of stopwords
stopwords = ["is", "the", "and", "a", "an", "to", "of", "in", "on", "for"]

# Function to clean text
def clean_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # Split words
    words = text.split()

    # Remove stopwords
    cleaned_words = [word for word in words if word not in stopwords]

    # Join cleaned words
    cleaned_text = " ".join(cleaned_words)

    return cleaned_text

# Test sentence
sentence = "Hello!!! This is a Simple example of the Text Cleaner, built in Python."

print("===== ORIGINAL TEXT =====")
print(sentence)

# Cleaned output
result = clean_text(sentence)

print("\n===== CLEANED TEXT =====")
print(result)