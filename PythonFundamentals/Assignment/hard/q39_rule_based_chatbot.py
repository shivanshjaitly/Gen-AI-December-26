# ============================================================
# Question 39 | Hard
# Topic: Functions, loops, and conditions
# ============================================================
#
# Question:
# Build a command-line chatbot. Keep asking for input until the user types bye. Rules: if the message contains hello or hi, reply Hello! How can I help you? If it contains python, reply Python is a programming language. If it contains genai, reply GenAI is used to generate new content. If it contains bye, reply Goodbye! Have a great day. Otherwise reply Sorry, I don't understand that. Convert the user message to lowercase before checking.
#
# Input:
# hello
# python
# java
# bye
#
# Output:
# Welcome to Python Chatbot!
# Type 'bye' to exit.
# You: hello
# Bot: Hello! How can I help you?
# You: python
# Bot: Python is a programming language.
# You: java
# Bot: Sorry, I don't understand that.
# You: bye
# Bot: Goodbye! Have a great day.
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def chatbot_response(user_input):
    # Return the chatbot reply for user_input.
    pass


class Main:
    def run(self):
        # Print the welcome lines, loop until bye, print each bot reply.
        pass


if __name__ == "__main__":
    Main().run()
