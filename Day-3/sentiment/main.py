
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.tree import DecisionTreeClassifier

# Sample reviews
reviews = [
    "I love this product",
    "This is very good",
    "Amazing experience",
    "I am happy with it",
    "The product is excellent",
    "I hate this product",
    "This is very bad",
    "Worst experience",
    "I am unhappy with it",
    "The product is terrible"
]

# Sentiment labels
sentiments = [
    "Positive", "Positive", "Positive",
    "Positive", "Positive",
    "Negative", "Negative", "Negative",
    "Negative", "Negative"
]


# Train the model
def train_model():
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(reviews)

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, sentiments)

    return model, vectorizer


# Check user input
def check_review(review):

    if review.strip() == "":
        return False

    if not any(char.isalpha() for char in review):
        return False

    return True


# Predict sentiment
def predict_sentiment(review, model, vectorizer):

    review_data = vectorizer.transform([review])
    prediction = model.predict(review_data)

    return prediction[0]


# Main program
model, vectorizer = train_model()

print("Sentiment model trained successfully!")

review = input("\nEnter a review: ")

if check_review(review):

    result = predict_sentiment(review, model, vectorizer)

    print("Predicted Sentiment:", result)

else:
    print("Error: Please enter valid review text!")
