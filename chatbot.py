print("Hello! I am a chatbot.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi there!")
    elif user == "how are you":
        print("Bot: I am fine, thank you!")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")