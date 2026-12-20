# Import required libraries
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

# Create sample dataset
data = {
    "message": [
        "Congratulations you won a free prize",
        "Win cash now click this link",
        "Claim your free mobile phone",
        "You have won a lottery",
        "Get a free gift today",
        "Earn money from home",
        "Limited offer buy now",
        "Congratulations claim your reward",
        "Free entry in lucky draw",
        "You won a cash prize",

        "Hello how are you",
        "Please call me tomorrow",
        "Meeting is scheduled today",
        "Can we meet this evening",
        "Your assignment is ready",
        "Please send me the notes",
        "I will reach home soon",
        "Thank you for your help",
        "Are you coming to college",
        "See you tomorrow"
    ],

    "label": [
        "spam", "spam", "spam", "spam", "spam",
        "spam", "spam", "spam", "spam", "spam",

        "ham", "ham", "ham", "ham", "ham",
        "ham", "ham", "ham", "ham", "ham"
    ]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

print("Dataset:")
print(df.head())

# Separate input and output
X = df["message"]
y = df["label"]

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(X)

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Create machine learning model
model = MultinomialNB()

# Train the model
model.fit(X_train, y_train)

# Predict results
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Test new messages
new_messages = [
    "Congratulations you won a free gift",
    "Please call me when you are free"
]

# Convert new messages into numerical features
new_data = vectorizer.transform(new_messages)

# Predict spam or ham
predictions = model.predict(new_data)

print("\nNew Message Predictions:")

for message, prediction in zip(new_messages, predictions):
    print("Message:", message)
    print("Prediction:", prediction)
    print("--------------------------")