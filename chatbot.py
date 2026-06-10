def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ("hi", "hello", "hey"):
        return "Hello! How can I help you today?"
    elif user_input in ("how are you", "how are you?"):
        return "I'm doing well. Thanks for asking!"
    elif user_input in ("what is your name", "what is your name?"):
        return "I am a simple rule-based chatbot."
    elif user_input in ("help", "what can you do", "what can you do?"):
        return "I can respond to greetings, simple questions, and exit commands."
    elif user_input in ("bye", "exit", "quit", "goodbye"):
        return "exit"
    else:
        return "Sorry, I don't understand that. Please try another message."


def main():
    print("Rule-Based Chatbot")
    print("Type 'bye', 'exit', or 'quit' to end the chat.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)

        if response == "exit":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot:", response)


if __name__ == "__main__":
    main()
