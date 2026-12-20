# CodeAlpha_Chatbot
🤖 Basic Python Chatbot

A simple rule-based chatbot developed using Python as part of the CodeAlpha Python Programming Internship.

📌 Project Description

This project is a console-based chatbot that interacts with the user using predefined questions and responses.

The chatbot can respond to common greetings and questions related to Python, programming, internships, and itself.

It also provides a help command and continues the conversation until the user enters "bye", "exit", "quit", or "goodbye".

✨ Features

- Responds to greetings such as "hello", "hi", and "hey"
- Answers "how are you"
- Tells the user its name
- Explains what it can do
- Gives a basic explanation of Python
- Answers whether Python is easy to learn
- Explains programming and coding
- Explains what an internship is
- Responds to "thank you"
- Provides a "help" command
- Supports multiple exit commands
- Handles unknown questions with a default response

🛠️ Technologies Used

- Python 3
- Functions
- "if-elif-else" statements
- "while" loop
- Strings
- Lists
- User input and output

📂 Project Structure

CodeAlpha_BasicChatbot/
│
├── chatbot.py
└── README.md

▶️ How to Run

1. Install Python

Make sure Python 3 is installed on your computer.

Check the Python version:

python --version

2. Clone the Repository

git clone <your-github-repository-link>

3. Open the Project Folder

cd CodeAlpha_BasicChatbot

4. Run the Program

python chatbot.py

💬 Example Conversation

================================
       PYTHON CHATBOT
================================
Hello! I am PyBot.
Type 'help' for available questions.
Type 'bye' to exit.
================================

You: hello
Bot: Hi! How can I help you?

You: what is python
Bot: Python is a popular and beginner-friendly programming language.

You: what is programming
Bot: Programming means writing instructions that tell a computer what to do.

You: what is an internship
Bot: An internship gives students practical experience in a professional environment.

You: thank you
Bot: You're welcome! 😊

You: bye
Bot: Goodbye! Have a nice day!

🧠 How the Chatbot Works

The chatbot uses a function called "chatbot_response()".

The user's input is converted to lowercase using:

user_input = user_input.lower().strip()

The program then compares the input with predefined conditions using "if-elif-else".

For example:

if user_input in ["hello", "hi", "hey"]:
    return "Hi! How can I help you?"

If the input does not match any predefined question, the chatbot returns a default response.

The "while" loop keeps the chatbot running until the user enters an exit command.

📚 Concepts Learned

This project helped me understand and practice:

- Python functions
- Conditional statements
- Loops
- Strings
- Lists
- User input
- Basic chatbot logic
- Input handling

🎓 Internship Information

Program: CodeAlpha Python Programming Internship

Task: Task 4 – Basic Chatbot

Developer: Pranav Shinde

📄 License

This project was created for educational and internship purposes.
