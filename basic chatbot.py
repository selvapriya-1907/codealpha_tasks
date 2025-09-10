def chatbot():
    print("🤖 Simple Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ").lower()
        if user_input in ["hello", "hi"]:
            print("Bot: Hi! 👋")
        elif user_input in ["how are you", "how are you doing"]:
            print("Bot: I'm fine, thanks! 😊")
        elif user_input in ["bye", "goodbye"]:
            print("Bot: Goodbye! 👋")
            break
        elif user_input == "exit":
            print("Bot: Exiting chat... 👋")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
