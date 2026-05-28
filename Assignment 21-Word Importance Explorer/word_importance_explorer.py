# Word Importance Explorer using TF-IDF

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# 5 Sample Documents
documents = [
    "Artificial Intelligence is transforming technology",
    "Machine Learning is a part of Artificial Intelligence",
    "Python is widely used in Machine Learning",
    "Data Science uses Python and Machine Learning",
    "Artificial Intelligence and Data Science are growing fields"
]

# Creating TF-IDF Vectorizer
vectorizer = TfidfVectorizer()

# Transform documents into TF-IDF matrix
tfidf_matrix = vectorizer.fit_transform(documents)

# Get feature names (words)
words = vectorizer.get_feature_names_out()

# Convert TF-IDF matrix to DataFrame
df = pd.DataFrame(tfidf_matrix.toarray(), columns=words)

print("===== TF-IDF MATRIX =====")
print(df)

# Finding top keywords in each document
print("\n===== TOP KEYWORDS =====")

for i, row in df.iterrows():

    # Sort words by TF-IDF score
    top_words = row.sort_values(ascending=False).head(3)

    print(f"\nDocument {i+1} Top Keywords:")
    
    for word, score in top_words.items():
        print(f"{word} --> {score:.3f}")

# Explanation
print("\n===== EXPLANATION =====")

print("1. TF-IDF helps identify important words in documents.")
print("2. Frequently used words across all documents get lower importance.")
print("3. Unique and meaningful words receive higher TF-IDF scores.")
print("4. Machine Learning and NLP systems use TF-IDF for text analysis.")
print("5. TF-IDF improves keyword extraction and document understanding.")