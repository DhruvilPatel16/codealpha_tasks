def chatbot_response(user_input):

    if user_input == "hello":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."

print("Basic Chatbot")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    response = chatbot_response(user)

    print("Bot:", response)

    if user == "bye":
        break