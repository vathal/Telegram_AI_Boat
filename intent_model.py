import json
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load intents
with open("intents.json", encoding="utf-8") as file:
    data = json.load(file)

sentences = []
labels = []

# Prepare training data
for intent in data["intents"]:
    for pattern in intent["patterns"]:
        sentences.append(pattern)
        labels.append(intent["tag"])

# Convert text to numbers
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(sentences)

# Train model
model = MultinomialNB()
model.fit(X, labels)


def get_response(message):
    X_test = vectorizer.transform([message])
    probabilities = model.predict_proba(X_test)
    confidence = max(probabilities[0])
    predicted_tag = model.predict(X_test)[0]

    if confidence < 0.5:
        return "Sorry, I didn't understand that clearly."

    for intent in data["intents"]:
        if intent["tag"] == predicted_tag:
            return random.choice(intent["responses"])
