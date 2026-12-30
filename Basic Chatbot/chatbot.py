
print("Welcome to Basic Chatbot!")
print("Chatbot: Hello! How can I help you?")
print("Chatbot: Type 'bye' to exit.")

while True:

    user_input = input("You: ").lower().strip()
    user_input = " ".join(user_input.split())

    if user_input == "hello":
        print("Chatbot: Hi! How are you?")

    elif user_input == "hi":
        print("Chatbot: Hello! Nice to meet you.")

    elif user_input == "how are you":
        print("Chatbot: I am fine. Thank you!")

    elif user_input == "what is your name":
        print("Chatbot: I am a Basic Chatbot.")

    elif user_input == "who created you":
        print("Chatbot: I was created using Python.")

    elif user_input == "what can you do":
        print("Chatbot: I can answer simple questions.")

    elif user_input == "thank you":
        print("Chatbot: You're welcome!")

    elif user_input == "bye":
        print("Chatbot: Goodbye! Have a nice day!")
        break

    else:
        print("Chatbot: Sorry, I don't understand.")
