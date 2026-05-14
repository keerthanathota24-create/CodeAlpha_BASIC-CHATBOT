print("Simple Chatbot")
while True:
    user = input("You: ")
    if user == "hello":
        print("Bot: Hi! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I am fine. How about you?")
    elif user == "what is your name?":
        print("Bot: I am a simple chatbot.")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")