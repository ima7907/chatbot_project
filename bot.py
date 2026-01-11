print("Bot: Hello! I am your first chatbot 🤖")
print("Bot: Type 'bye' to exit")

while True:
    user = input("You: ").lower()

    if "hi" in user or "hello" in user:
        print("Bot: Hello! How can I help you?")

    elif "name" in user:
        print("Bot: I am a beginner chatbot.")

    elif "bye" in user:
        print("Bot: Goodbye! 👋")
        break

    else:
        print("Bot: Sorry, I didn't understand.")