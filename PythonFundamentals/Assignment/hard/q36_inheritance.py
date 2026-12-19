# ============================================================
# Question 36 | Hard
# Topic: OOP inheritance
# ============================================================
#
# Question:
# Create a class Person with attribute name. Create a class Student that inherits from Person and adds attribute course. Create Student("Rahul", "GenAI") and print the name and course.
#
# Input:
# No input required.
#
# Output:
# Name: Rahul
# Course: GenAI
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

class Person:
    def __init__(self, name):
        # Store name.
        pass


class Student(Person):
    def __init__(self, name, course):
        # Store name using Person and store course.
        pass


class Main:
    def run(self):
        # Create Student("Rahul", "GenAI") and print name and course.
        pass


if __name__ == "__main__":
    Main().run()
