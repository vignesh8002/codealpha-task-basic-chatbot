def chatbot():
    print("=" * 40)
    print("      Welcome to Basic Chatbot")
    print("Type 'bye' to end the conversation")
    print("=" * 40)

    while True:
        user = input("\nYou: ").strip().lower()

        if user == "hello":
            print("Bot: Hello! Nice to meet you.")
        
        elif user == "hi":
            print("Bot: Hi there!")
        
        elif user == "how are you":
            print("Bot: I'm doing great. Thanks for asking!")
        
        elif user == "what is your name":
            print("Bot: My name is CodeAlpha Chatbot.")
        
        elif user == "who created you":
            print("Bot: I was created by Vignesh using Python.")
        
        elif user == "help":
            print("Bot: You can ask me:")
            print("     - hello")
            print("     - hi")
            print("     - how are you")
            print("     - what is your name")
            print("     - who created you")
            print("     - bye")
        
        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break
        
        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")

chatbot()