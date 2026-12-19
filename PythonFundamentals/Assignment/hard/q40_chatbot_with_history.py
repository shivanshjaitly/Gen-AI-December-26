# ============================================================
# Question 40 | Hard
# Topic: Chatbot, files, and functions
# ============================================================
#
# Question:
# Extend the chatbot from Question 39. After every turn, append the user message and bot reply to chat_history.txt in this format: You: <message> then Bot: <reply>. Keep the same reply rules and stop when the user types bye.
#
# Input:
# hi
# bye
#
# Output:
# Welcome to Python Chatbot!
# Type 'bye' to exit.
# You: hi
# Bot: Hello! How can I help you?
# You: bye
# Bot: Goodbye! Have a great day.
#
# chat_history.txt contents:
# You: hi
# Bot: Hello! How can I help you?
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


def save_history(path, user_input, bot_reply):
    # Append the user message and bot reply to the history file.
    pass


class Main:
    def run(self):
        # Run the chatbot loop and save every turn to chat_history.txt.
        pass


if __name__ == "__main__":
    Main().run()
