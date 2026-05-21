import json
import random
from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext

# Load intents data
with open('intents.json') as file:
    data = json.load(file)

# Function to get bot response
def get_response(user_input):

    user_input = user_input.lower()

    # Time feature
    if "time" in user_input:
        current_time = datetime.now().strftime("%I:%M %p")
        return "Current time is " + current_time

    # Search intents
    for intent in data["intents"]:

        for pattern in intent["patterns"]:

            if user_input == pattern.lower():

                return random.choice(intent["responses"])

    return "Sorry, I don't understand."

# Send message function
def send_message():

    user_message = user_entry.get()

    if user_message.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_message + "\n")

    bot_reply = get_response(user_message)

    chat_area.insert(tk.END, "Bot: " + bot_reply + "\n\n")

    user_entry.delete(0, tk.END)

# Create GUI window
window = tk.Tk()
window.title("IntelliChat AI Bot")
window.geometry("500x500")

# Chat area
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=60, height=20)
chat_area.pack(pady=10)

# User input field
user_entry = tk.Entry(window, width=40)
user_entry.pack(side=tk.LEFT, padx=10, pady=10)

# Send button
send_button = tk.Button(window, text="Send", command=send_message)
send_button.pack(side=tk.LEFT)

# Run application
window.mainloop()