import nltk
import random
from nltk.tokenize import wordpunct_tokenize

# Chatbot responses
responses = {
    "hello": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you."
    ],
    "name": [
        "I am an AI chatbot.",
        "My name is Python Chatbot."
    ],
    "help": [
        "I can answer basic questions.",
        "You can ask me about Python, AI or programming."
    ],
    "python": [
        "Python is a popular programming language.",
        "Python is used in AI, machine learning and web development."
    ],
    "ai": [
        "AI stands for Artificial Intelligence.",
        "AI helps computers perform tasks that normally require human intelligence."
    ],
    "bye": [
        "Goodbye! Have a nice day.",
        "See you again!"
    ]
}

def chatbot(user_input):

    # Convert input into lowercase words
    words = wordpunct_tokenize(user_input.lower())

    # Find matching keyword
    for word in words:
        if word in responses:
            return random.choice(responses[word])

    return "Sorry, I don't understand. Please ask another question."


print("================================")
print("       PYTHON AI CHATBOT")
print("================================")
print("Type 'bye' to exit the chatbot.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower().strip() == "bye":
        print("Bot:", random.choice(responses["bye"]))
        break

    answer = chatbot(user_input)

    print("Bot:", answer)
