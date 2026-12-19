# ============================================================
# Question 37 | Hard
# Topic: JSON, files, and exceptions
# ============================================================
#
# Question:
# Read config.json from the same folder as this script. The file contains {"model": "gpt-model", "temperature": 0.2}. Print the model name. If the file is missing, print Config file not found. Do not crash.
#
# Input:
# No input required.
# Create config.json before running the success case.
#
# Output:
# Success case:
# Model: gpt-model
#
# Missing file case:
# Config file not found
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def load_config(path):
    # Read config.json and return the dictionary.
    # If the file is missing, handle the error.
    pass


class Main:
    def run(self):
        # Call load_config and print the model name, or the missing-file message.
        pass


if __name__ == "__main__":
    Main().run()
