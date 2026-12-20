def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"

    # How are you
    elif user_input in ["how are you", "how are you doing"]:
        return "I'm fine, thanks!"

    # User's name
    elif user_input in ["what is your name", "your name"]:
        return "I'm PyBot, a simple Python chatbot."

    # About chatbot
    elif user_input in ["who are you", "tell me about yourself"]:
        return "I am a simple rule-based chatbot created using Python."

    # Python
    elif user_input in ["what is python", "tell me about python"]:
        return "Python is a popular and beginner-friendly programming language."

    # Python difficulty
    elif user_input in ["is python easy", "is python difficult"]:
        return "Yes, Python is considered easy to learn because of its simple syntax."

    # Capabilities
    elif user_input in ["what can you do", "what do you do"]:
        return "I can answer basic questions and have a simple conversation with you."

    # Internship
    elif user_input in ["what is internship", "what is an internship"]:
        return "An internship gives students practical experience in a professional environment."

    # Programming
    elif user_input in ["what is programming", "what is coding"]:
        return "Programming means writing instructions that tell a computer what to do."

    # Thank you
    elif user_input in ["thank you", "thanks"]:
        return "You're welcome! 😊"

    # Help
    elif user_input == "help":
        return "You can ask me about Python, programming, internships, my name, or say hello."

    # Goodbye
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a nice day!"

    # Unknown question
    else:
        return "Sorry, I don't understand that. Type 'help' to see what you can ask."


# Main program

print("================================")
print("       PYTHON CHATBOT")
print("================================")
print("Hello! I am PyBot.")
print("Type 'help' for available questions.")
print("Type 'bye' to exit.")
print("================================")


while True:

    user_input = input("\nYou: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
        break
