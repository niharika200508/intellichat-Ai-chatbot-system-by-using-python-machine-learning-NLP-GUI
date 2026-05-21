import json
import random

# Load intents data
with open('intents.json') as file:
    data = json.load(file)

print("IntelliChat AI Bot Started!")
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "quit":
        print("Bot: Goodbye!")
        break

    found = False

    for intent in data["intents"]:
        for pattern in intent["patterns"]:

            if user_input == pattern.lower():
                response = random.choice(intent["responses"])
                print("Bot:", response)
                found = True

    if not found:
        print("Bot: Sorry, I don't understand.")