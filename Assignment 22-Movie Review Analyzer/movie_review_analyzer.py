# Movie Review Analyzer

# Positive and Negative word lists
positive_words = ["good", "excellent", "amazing", "great", "super", "fantastic", "love", "best"]
negative_words = ["bad", "worst", "boring", "poor", "hate", "terrible", "awful", "disappointing"]

# Function for sentiment analysis
def analyze_sentiment(review):

    # Convert review to lowercase
    review = review.lower()

    positive_score = 0
    negative_score = 0

    # Splitting words
    words = review.split()

    # Counting positive and negative words
    for word in words:
        if word in positive_words:
            positive_score += 1
        elif word in negative_words:
            negative_score += 1

    # Determining sentiment
    if positive_score > negative_score:
        return "Positive Review"
    elif negative_score > positive_score:
        return "Negative Review"
    else:
        return "Neutral Review"

# 5 Movie Reviews
reviews = [
    "The movie was amazing and fantastic",
    "This film was boring and terrible",
    "I love the acting and story",
    "The movie was disappointing and bad",
    "It was a good movie with great visuals"
]

# Testing reviews
print("===== MOVIE REVIEW ANALYZER =====")

for i, review in enumerate(reviews, start=1):
    sentiment = analyze_sentiment(review)

    print(f"\nReview {i}: {review}")
    print(f"Sentiment: {sentiment}")