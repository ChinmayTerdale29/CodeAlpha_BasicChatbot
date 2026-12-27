def reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple Python chatbot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


print("Chatbot started. Type 'bye' to exit.")

while True:
    message = input("You: ").lower().strip(" ?!.")
    print("Bot:", reply(message))

    if message == "bye":
        break