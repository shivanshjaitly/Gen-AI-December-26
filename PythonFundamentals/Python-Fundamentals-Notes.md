# Python Before GenAI

## Complete Beginner-to-Builder Handbook

> **Audience:** Students who are new to Python and want to build
> Generative AI applications\
> **Level:** Beginner → practical foundations\
> **Purpose:** Learn Python concepts, understand *why* they exist, write
> code, debug it, and connect every major concept to GenAI engineering.

------------------------------------------------------------------------

## How to use this handbook

This is designed to be both a self-study guide and a classroom
companion.

For every topic, follow this loop:

1.  **Understand** the idea in plain language.
2.  **Relate** it to a real-world problem.
3.  **Read** the code and predict its output.
4.  **Run** the code yourself.
5.  **Modify** one thing and observe what changes.
6.  **Practise** without looking at the solution.
7.  **Connect** the concept to a GenAI application.

### Learning outcomes

By the end, you should be able to:

-   Write and run Python programs.
-   Work with variables, types, operators, conditions and loops.
-   Choose appropriate data structures.
-   Write reusable functions.
-   Handle errors safely.
-   Read and write files, including JSON.
-   Organise code using modules and packages.
-   Create and use virtual environments and install packages.
-   Understand classes and the core principles of OOP.
-   Make HTTP requests and understand API request/response data.
-   Explain how Python is used to build LLM-powered applications.

------------------------------------------------------------------------

# 1. Today's learning roadmap

## Python before GenAI

Recommended instructor-led session: approximately **3--3.5 hours**. This
is a guided foundation session, not a promise that every topic can be
mastered in one sitting.

  ------------------------------------------------------------------------
  \#               Topic            What we cover           Suggested time
  ---------------- ---------------- ---------------- ---------------------
  1                Introduction to  What, why, use                  15 min
                   Python           cases, Python in 
                                    AI               

  2                Environment      Interpreter, VS                 10 min
                   setup            Code, terminal,  
                                    scripts          

  3                Syntax and       Variables,                      25 min
                   fundamentals     types,           
                                    operators,       
                                    input/output     

  4                Conditions and   `if`, `elif`,                   20 min
                   loops            `else`, `for`,   
                                    `while`          

  5                Data structures  List, tuple,                    30 min
                                    set, dictionary  

  6                Functions and    Parameters,                     20 min
                   exceptions       return, scope,   
                                    `try/except`     

  7                Files, modules   File I/O,                       25 min
                   and packages     imports, `pip`,  
                                    `venv`           

  8                OOP foundations  Classes,                        20 min
                                    objects,         
                                    constructors,    
                                    methods          

  9                Python for GenAI JSON, HTTP,                     20 min
                                    APIs, LLM        
                                    workflow         

  10               Coding challenge Mini project and                15 min
                   and recap        questions        
  ------------------------------------------------------------------------

**Instructor note:** If the class is strictly limited to 3 hours,
demonstrate OOP and API integration briefly and assign the longer
exercises as homework.

------------------------------------------------------------------------

# 2. Introduction to Python

## 2.1 What is Python?

Python is a high-level, general-purpose programming language known for
readable syntax and a large ecosystem of libraries.

It is used to build applications, automate tasks, process data, create
APIs, and develop AI/ML systems.

Example:

``` python
print("Hello, Python!")
```

The instruction `print()` displays information in the terminal.

## 2.2 Why do we use Python?

-   **Readable syntax:** Code is relatively easy to read and write.
-   **Productivity:** Developers can build prototypes and applications
    quickly.
-   **Libraries:** Many ready-made packages solve common problems.
-   **AI ecosystem:** Popular AI and data tools support Python.
-   **Integration:** Python can communicate with databases, APIs, files
    and services.
-   **Community:** Documentation, tutorials and open-source projects are
    widely available.

Python is not the only language used in AI. Other languages are also
important, but Python is a common choice for AI experimentation and
application development.

## 2.3 Where is Python used?

  Area                      Example
  ------------------------- ---------------------------------------
  Web/backend               FastAPI, Django, Flask
  AI and machine learning   PyTorch, scikit-learn
  Generative AI             LLM APIs, LangChain, model tooling
  Data engineering          Pandas, PySpark
  Automation                File processing, scripts
  Testing                   pytest
  DevOps tooling            Automation and infrastructure scripts

## 2.4 Why Python for GenAI?

A GenAI application often needs to:

1.  Accept a user's question.
2.  Validate and prepare the input.
3.  Build a prompt.
4.  Send an HTTP request to an AI model.
5.  Process the model response.
6.  Return the result to the user.
7.  Optionally store conversation history or retrieve documents.

Python has libraries and language features for each of these steps.

------------------------------------------------------------------------

# 3. Python installation and development environment

## 3.1 What is the Python interpreter?

The interpreter is the program that executes Python code.

Check installation:

``` bash
python3 --version
```

On some systems, the command is:

``` bash
python --version
```

## 3.2 What is VS Code?

Visual Studio Code is a code editor. With the Python extension, it
provides features such as syntax highlighting, code completion,
debugging and interpreter selection.

Useful setup:

1.  Install Python 3.
2.  Install Visual Studio Code.
3.  Install the Microsoft Python extension.
4.  Open a project folder.
5.  Select the correct Python interpreter.
6.  Create a file named `main.py`.

## 3.3 Run a Python file

``` python
# main.py
print("My first Python program")
```

Run it from the terminal:

``` bash
python3 main.py
```

A Python source file normally uses the `.py` extension.

## 3.4 Terminal basics

  Command             Purpose
  ------------------- --------------------------------------
  `pwd`               Show current directory (macOS/Linux)
  `ls`                List files (macOS/Linux)
  `cd folder_name`    Move into a directory
  `cd ..`             Move to parent directory
  `python3 main.py`   Execute a Python script
  `mkdir project`     Create a directory

**Remember:** `cd` changes directories; it does not open or execute a
`.py` file.

------------------------------------------------------------------------

# 4. Python syntax and fundamentals

## 4.1 Comments

Comments explain code and are ignored by Python.

``` python
# This is a single-line comment

print("Hello")
```

Use comments to explain *why* something is done, not to repeat obvious
code.

## 4.2 Variables

A variable is a name that refers to an object/value.

``` python
student_name = "Aarav"
age = 21
course = "Generative AI"

print(student_name)
print(age)
print(course)
```

Python does not require a separate type declaration for ordinary
variables.

### Naming rules

-   Names can contain letters, digits and underscores.
-   A name cannot begin with a digit.
-   Names are case-sensitive.
-   Python keywords cannot be used as variable names.
-   Prefer descriptive `snake_case` names.

``` python
student_name = "Aarav"  # good
studentAge = 21         # valid, but snake_case is conventional
```

## 4.3 Data types

A data type describes the kind of value an object represents.

  Type         Example      Meaning
  ------------ ------------ --------------------
  `int`        `25`         Integer
  `float`      `78.5`       Decimal number
  `str`        `"Python"`   Text
  `bool`       `True`       Boolean value
  `NoneType`   `None`       Absence of a value

``` python
name = "Aarav"
age = 21
percentage = 86.5
is_enrolled = True
middle_name = None

print(type(name))
print(type(age))
print(type(percentage))
print(type(is_enrolled))
print(type(middle_name))
```

`type()` returns the type of an object.

## 4.4 Dynamic typing

Python is dynamically typed: a variable name can refer to values of
different types at different times.

``` python
value = 100
print(type(value))

value = "One hundred"
print(type(value))
```

This does not mean Python has no types. Values still have types; the
variable name is not permanently restricted to one type.

## 4.5 Type conversion

Convert values when an operation requires a different type.

``` python
age_text = "21"
age = int(age_text)

price_text = "99.50"
price = float(price_text)

number = 500
number_text = str(number)

print(age + 1)
print(price)
print(number_text)
```

Common conversions: `int()`, `float()`, `str()`, `bool()`.

A common beginner error:

``` python
age = input("Enter age: ")
print(age + 1)  # TypeError: input() returns a string
```

Correct:

``` python
age = int(input("Enter age: "))
print(age + 1)
```

## 4.6 Input and output

`input()` reads text from the user. `print()` displays output.

``` python
name = input("Enter your name: ")
print("Welcome,", name)
```

Formatted strings (f-strings) make it easy to insert values:

``` python
name = "Aarav"
age = 21

print(f"My name is {name} and I am {age} years old.")
```

## 4.7 Operators

### Arithmetic operators

  Operator   Meaning          Example
  ---------- ---------------- -----------------------
  `+`        Addition         `10 + 3` → `13`
  `-`        Subtraction      `10 - 3` → `7`
  `*`        Multiplication   `10 * 3` → `30`
  `/`        Division         `10 / 3` → `3.333...`
  `//`       Floor division   `10 // 3` → `3`
  `%`        Remainder        `10 % 3` → `1`
  `**`       Exponent         `2 ** 3` → `8`

### Comparison operators

`==`, `!=`, `>`, `<`, `>=`, `<=` compare values and return a Boolean.

``` python
age = 20
print(age >= 18)  # True
print(age == 21)  # False
```

### Logical operators

`and`, `or`, `not` combine or invert Boolean expressions.

``` python
age = 22
has_id = True

print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)
```

### Assignment operators

``` python
score = 10
score += 5  # score = score + 5
score -= 2
score *= 2
print(score)
```

### Membership operators

`in` and `not in` test membership.

``` python
allowed_roles = ["admin", "teacher"]

print("admin" in allowed_roles)
print("student" not in allowed_roles)
```

------------------------------------------------------------------------

# 5. Conditional statements

Conditional statements let a program make decisions.

## 5.1 `if`

``` python
age = 20

if age >= 18:
    print("Adult")
```

## 5.2 `if-else`

``` python
number = 7

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

## 5.3 `if-elif-else`

``` python
marks = 82

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print(grade)
```

Python checks conditions from top to bottom and executes the first
matching branch.

## 5.4 Indentation

Indentation defines a block of code in Python.

``` python
if True:
    print("Inside the if block")

print("Outside the if block")
```

Use consistent indentation (normally four spaces).

## 5.5 Real-world use in GenAI

Conditions can be used to:

-   Reject empty prompts.
-   Check whether a user is authenticated.
-   Select a model based on a task.
-   Handle whether retrieved documents were found.
-   Choose a fallback response when an API fails.

Example:

``` python
user_prompt = input("Ask a question: ").strip()

if not user_prompt:
    print("Please enter a question.")
else:
    print("Ready to process:", user_prompt)
```

------------------------------------------------------------------------

# 6. Loops

Loops repeat a block of code.

## 6.1 `for` loop

Use a `for` loop to iterate over an iterable such as a list or string.

``` python
topics = ["Python", "APIs", "LLMs"]

for topic in topics:
    print(topic)
```

## 6.2 `range()`

``` python
for number in range(1, 6):
    print(number)
```

`range(1, 6)` produces 1, 2, 3, 4, 5. The stop value is excluded.

## 6.3 `while` loop

Repeats while a condition remains true.

``` python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Ensure the condition eventually becomes false; otherwise, the loop may
run indefinitely.

## 6.4 `break`

Stops the nearest enclosing loop.

``` python
for number in range(1, 10):
    if number == 5:
        break
    print(number)
```

## 6.5 `continue`

Skips the rest of the current iteration and moves to the next iteration.

``` python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

## 6.6 `enumerate()`

Provides an index and value while iterating.

``` python
topics = ["Python", "JSON", "RAG"]

for index, topic in enumerate(topics, start=1):
    print(index, topic)
```

## 6.7 Real-world GenAI use

A loop may process multiple documents, chunks, messages or records.

``` python
documents = ["notes.txt", "guide.txt", "faq.txt"]

for document in documents:
    print(f"Processing {document}")
```

------------------------------------------------------------------------

# 7. Python data structures

A data structure organises data so that a program can store and work
with it effectively.

## 7.1 List

A list is ordered, mutable and allows duplicate values.

``` python
topics = ["Python", "APIs", "LLMs"]

print(topics[0])  # Python

topics.append("RAG")
topics.remove("APIs")

print(topics)
```

Useful methods:

  Method            Purpose
  ----------------- -----------------------------
  `append(x)`       Add one item at the end
  `extend(items)`   Add multiple items
  `insert(i, x)`    Insert at an index
  `remove(x)`       Remove first matching value
  `pop()`           Remove and return an item
  `sort()`          Sort the list
  `count(x)`        Count occurrences

Lists are useful for ordered collections such as chat messages or
retrieved document chunks.

## 7.2 Tuple

A tuple is ordered and immutable.

``` python
coordinates = (12.9, 77.6)

print(coordinates[0])
```

You cannot replace an item in a tuple after creation.

Use tuples for fixed collections of values where immutability is useful.

## 7.3 Set

A set stores unique elements and does not provide positional indexing.

``` python
skills = {"Python", "SQL", "Python", "AI"}

print(skills)  # Python appears only once

skills.add("APIs")
skills.discard("SQL")
```

Set operations:

``` python
a = {"Python", "Java"}
b = {"Python", "SQL"}

print(a | b)  # Union
print(a & b)  # Intersection
print(a - b)  # Difference
```

Use sets for uniqueness and membership checks.

## 7.4 Dictionary

A dictionary stores key-value pairs.

``` python
student = {
    "name": "Aarav",
    "age": 21,
    "course": "GenAI"
}

print(student["name"])
print(student.get("age"))

student["city"] = "Jaipur"
student["age"] = 22

print(student)
```

`get()` can return a default when a key is missing:

``` python
print(student.get("email", "Not provided"))
```

Iterating:

``` python
for key, value in student.items():
    print(key, value)
```

Dictionaries are especially important in GenAI because JSON objects, API
payloads, model settings and message structures commonly map to Python
dictionaries.

## 7.5 Comparison

  ----------------------------------------------------------------------------------
  Structure      Ordered?            Mutable?       Duplicates?    Common use
  -------------- ------------------- -------------- -------------- -----------------
  List           Yes                 Yes            Yes            Ordered
                                                                   messages/chunks

  Tuple          Yes                 No             Yes            Fixed grouped
                                                                   values

  Set            No positional order Yes            No             Unique values

  Dictionary     Insertion-ordered   Yes            Keys unique    Structured
                                                                   key-value data
  ----------------------------------------------------------------------------------

## 7.6 List comprehension

A concise way to create a list from an iterable.

``` python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```

With a condition:

``` python
even_numbers = [number for number in numbers if number % 2 == 0]
print(even_numbers)
```

Do not use comprehensions when a normal loop would be clearer.

------------------------------------------------------------------------

# 8. Functions

A function is a reusable block of code designed to perform a task.

## 8.1 Why functions?

Without functions, the same logic may be copied into multiple places.
Functions reduce duplication and make code easier to test and maintain.

## 8.2 Define and call a function

``` python
def greet():
    print("Welcome to Python")

greet()
```

-   `def` defines a function.
-   `greet` is the function name.
-   `()` contains parameters, if any.
-   Calling `greet()` executes its body.

## 8.3 Parameters and arguments

``` python
def greet(name):
    print(f"Hello, {name}")

greet("Aarav")
```

`name` is a parameter. `"Aarav"` is the argument supplied in the call.

## 8.4 Return values

`return` sends a result back to the caller.

``` python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

`print()` displays a value; `return` makes a value available to the code
that called the function.

## 8.5 Default parameters

``` python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Aarav"))
print(greet("Aarav", "Welcome"))
```

## 8.6 Keyword arguments

``` python
def create_profile(name, course):
    return {"name": name, "course": course}

profile = create_profile(course="GenAI", name="Aarav")
print(profile)
```

## 8.7 Variable scope

A local variable is created inside a function and is normally available
only within that function.

``` python
def calculate():
    result = 10 + 20
    return result

print(calculate())
```

Prefer passing values through parameters and returning results rather
than relying on global variables.

## 8.8 Functions in GenAI

Functions can separate prompt creation, model calls, validation and
response formatting.

``` python
def build_prompt(question):
    return f"Explain this topic to a beginner: {question}"

prompt = build_prompt("What is an embedding?")
print(prompt)
```

This is prompt construction, not yet an actual LLM call.

------------------------------------------------------------------------

# 9. Exception handling

An exception is an error condition raised while a program is running.

Exception handling allows us to respond to expected failures instead of
letting the application terminate unexpectedly.

## 9.1 `try` and `except`

``` python
try:
    number = int(input("Enter a number: "))
    print(100 / number)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

## 9.2 `else` and `finally`

``` python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except (ValueError, ZeroDivisionError) as error:
    print("Operation failed:", error)

else:
    print("Result:", result)

finally:
    print("Execution finished.")
```

-   `try`: Code that may raise an exception.
-   `except`: Handles a matching exception.
-   `else`: Runs if the `try` block completes without an exception.
-   `finally`: Runs whether an exception occurred or not.

## 9.3 Raise an exception

``` python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

Use specific exceptions and meaningful error messages. Avoid catching
every exception without a reason.

## 9.4 GenAI relevance

Exception handling is useful when:

-   An API times out.
-   Authentication fails.
-   A file is missing.
-   A response is not valid JSON.
-   A user sends invalid input.
-   A model provider returns an error.

------------------------------------------------------------------------

# 10. File handling

File handling allows a program to store and retrieve information beyond
the lifetime of the program.

## 10.1 Write a file

``` python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python before GenAI")

print("File written successfully")
```

`w` creates the file if needed and truncates existing content.

## 10.2 Read a file

``` python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

The file must exist in the path being opened.

## 10.3 Append to a file

``` python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("\nNow learning Generative AI")
```

Append mode adds content at the end.

## 10.4 Common file modes

  -----------------------------------------------------------------------
  Mode                    Meaning                 Behaviour
  ----------------------- ----------------------- -----------------------
  `r`                     Read                    File must exist

  `w`                     Write                   Creates or truncates

  `a`                     Append                  Creates or writes at
                                                  end

  `x`                     Exclusive create        Fails if file exists

  `r+`                    Read and write          Existing file required;
                                                  no initial truncation

  `w+`                    Write and read          Creates or truncates

  `a+`                    Append and read         Creates if missing;
                                                  writes at end

  `rb`                    Read binary             Reads bytes

  `wb`                    Write binary            Writes bytes and
                                                  truncates

  `ab`                    Append binary           Appends bytes
  -----------------------------------------------------------------------

The `+` means reading and writing are both enabled. `b` means binary
mode. Text mode is the default.

## 10.5 Read methods

``` python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())       # Entire remaining content
```

``` python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.readline())   # One line
```

``` python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.readlines())  # List of lines
```

## 10.6 Write methods

``` python
with open("topics.txt", "w", encoding="utf-8") as file:
    file.write("Python\n")
    file.write("GenAI\n")
```

``` python
topics = ["Python\n", "APIs\n", "RAG\n"]

with open("topics.txt", "w", encoding="utf-8") as file:
    file.writelines(topics)
```

`write()` and `writelines()` do not automatically add newline
characters.

## 10.7 File cursor: `tell()` and `seek()`

``` python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.tell())
    print(file.read(5))
    print(file.tell())
    file.seek(0)
    print(file.read())
```

-   `tell()` reports the current stream position.
-   `seek(0)` moves to the beginning.

## 10.8 Check paths and files

``` python
from pathlib import Path

path = Path("notes.txt")

print(path.exists())
print(path.is_file())
print(path.resolve())
```

`pathlib` is a modern, cross-platform way to work with paths.

## 10.9 Handle file errors

``` python
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("The file does not exist.")

except PermissionError:
    print("You do not have permission to read this file.")
```

## 10.10 Important: where is the file created?

Relative paths are resolved from the current working directory, which
may differ from the directory containing the Python script.

``` python
from pathlib import Path

print("Current working directory:", Path.cwd())
```

------------------------------------------------------------------------

# 11. Modules and packages

## 11.1 What is a module?

A module is a Python file (`.py`) that can contain functions, classes
and variables.

Example project:

``` text
calculator_project/
├── main.py
└── math_operations.py
```

`math_operations.py`:

``` python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

`main.py`:

``` python
import math_operations

print(math_operations.add(10, 20))
print(math_operations.multiply(10, 20))
```

Run from `calculator_project`:

``` bash
python3 main.py
```

## 11.2 Different import styles

``` python
import math_operations
print(math_operations.add(2, 3))
```

``` python
from math_operations import add
print(add(2, 3))
```

``` python
import math_operations as mo
print(mo.add(2, 3))
```

Prefer clear imports. Avoid wildcard imports such as
`from module import *` in normal application code.

## 11.3 What is a package?

A package is a way to organise related modules in directories.

``` text
project/
├── main.py
└── calculator/
    ├── __init__.py
    ├── addition.py
    └── multiplication.py
```

`calculator/addition.py`:

``` python
def add(a, b):
    return a + b
```

`main.py`:

``` python
from calculator.addition import add

print(add(10, 20))
```

Run from the project root:

``` bash
python3 main.py
```

`__init__.py` is commonly used to mark and initialise a regular package.
Python also supports namespace packages without it.

## 11.4 Module versus package

  Module                   Package
  ------------------------ ------------------------------
  Usually one `.py` file   A directory grouping modules
  Contains code            Organises related code
  Example: `addition.py`   Example: `calculator/`

## 11.5 Standard library and third-party packages

Python includes a standard library:

``` python
import math
import random
import json
from datetime import datetime

print(math.sqrt(25))
print(random.randint(1, 10))
print(datetime.now())
```

Third-party packages are installed separately, for example `requests`,
`pandas` or `fastapi`.

------------------------------------------------------------------------

# 12. pip and virtual environments

## 12.1 What is pip?

`pip` is the standard package installer commonly used to install Python
packages from the Python Package Index (PyPI).

``` bash
python3 -m pip install requests
```

Verify installation:

``` bash
python3 -m pip show requests
```

Use `python -m pip` or `python3 -m pip` so pip is associated with the
interpreter you intend to use.

## 12.2 What is a virtual environment?

A virtual environment is an isolated Python environment for a project.
It keeps project dependencies separate from other projects and the
system Python installation.

Imagine:

-   Project A requires one version of a library.
-   Project B requires another version.
-   Installing everything globally can create dependency conflicts.

Virtual environments help isolate these dependencies.

## 12.3 Create a virtual environment

``` bash
python3 -m venv .venv
```

## 12.4 Activate it

macOS/Linux:

``` bash
source .venv/bin/activate
```

Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

After activation, the terminal often shows `(.venv)`.

## 12.5 Install a package

``` bash
python -m pip install requests
```

## 12.6 Save dependencies

``` bash
python -m pip freeze > requirements.txt
```

Install dependencies from the file:

``` bash
python -m pip install -r requirements.txt
```

## 12.7 Deactivate

``` bash
deactivate
```

Do not commit the `.venv` directory to Git. Commit `requirements.txt` or
an appropriate dependency lock file instead.

------------------------------------------------------------------------

# 13. Object-Oriented Programming (OOP)

OOP is a programming approach that organises related data and behaviour
into objects.

## 13.1 Why OOP?

Consider a student management application. Each student has data such as
name and marks, and behaviours such as displaying details or calculating
a grade.

A class gives us a reusable blueprint for creating such objects.

## 13.2 Class and object

-   **Class:** Blueprint that defines attributes and methods.
-   **Object:** An instance created from a class.
-   **Attribute:** Data associated with an object.
-   **Method:** A function defined inside a class.

``` python
class Student:
    def introduce(self):
        print("I am a student")

student1 = Student()
student1.introduce()
```

`Student` is the class. `student1` is an object.

## 13.3 Constructor: `__init__`

`__init__` initialises a newly created object.

``` python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")

student1 = Student("Aarav", 85)
student1.display()
```

-   `self` refers to the current instance.
-   `self.name` and `self.marks` are instance attributes.
-   `display()` is an instance method.

## 13.4 Instance attributes and class attributes

``` python
class Student:
    institute = "CodeKerdos"  # Class attribute

    def __init__(self, name):
        self.name = name      # Instance attribute

a = Student("Aarav")
b = Student("Meera")

print(a.name)
print(b.name)
print(a.institute)
```

A class attribute is shared through the class, while each instance has
its own instance attributes.

## 13.5 The four pillars of OOP

### 1. Encapsulation

Encapsulation groups data and related methods together and provides
controlled ways to interact with an object's state.

Python uses naming conventions rather than strict private access
modifiers:

``` python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount

    def get_balance(self):
        return self._balance

account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())
```

A leading underscore indicates that an attribute is intended for
internal use.

### 2. Inheritance

A child class can reuse and extend behaviour from a parent class.

``` python
class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def bark(self):
        print("Woof!")

dog = Dog()
dog.speak()
dog.bark()
```

### 3. Polymorphism

Different objects can provide their own implementation of a common
method or interface.

``` python
class EmailNotification:
    def send(self):
        print("Sending email")

class SMSNotification:
    def send(self):
        print("Sending SMS")

for notification in [EmailNotification(), SMSNotification()]:
    notification.send()
```

The same method call, `send()`, produces behaviour appropriate to each
object.

### 4. Abstraction

Abstraction exposes essential behaviour while hiding implementation
details. Python's `abc` module supports abstract base classes.

``` python
from abc import ABC, abstractmethod

class Model(ABC):
    @abstractmethod
    def generate(self, prompt):
        pass

class DemoModel(Model):
    def generate(self, prompt):
        return f"Generated response for: {prompt}"

model = DemoModel()
print(model.generate("Explain Python"))
```

An abstract class cannot be instantiated until its abstract methods are
implemented.

## 13.6 Composition

Composition means one object contains or uses another object.

``` python
class PromptBuilder:
    def build(self, question):
        return f"Answer this question: {question}"

class Chatbot:
    def __init__(self):
        self.prompt_builder = PromptBuilder()

    def ask(self, question):
        prompt = self.prompt_builder.build(question)
        return prompt

bot = Chatbot()
print(bot.ask("What is RAG?"))
```

Composition is often a practical way to combine responsibilities without
deep inheritance trees.

## 13.7 When is OOP useful in GenAI?

OOP can help organise:

-   Model-provider clients.
-   Prompt templates.
-   Document processors.
-   Retrieval components.
-   Chat sessions.
-   Application services.

Not every Python program needs classes. Small scripts and simple
transformations are often clearer with functions.

------------------------------------------------------------------------

# 14. Useful Python concepts before GenAI

## 14.1 `None`

`None` represents the absence of a value.

``` python
response = None

if response is None:
    print("No response yet")
```

Use `is None` rather than `== None`.

## 14.2 Truthy and falsy values

Some values behave as false in conditions, including `False`, `None`,
`0`, `""`, `[]`, `{}` and `set()`.

``` python
prompt = ""

if not prompt:
    print("Prompt is empty")
```

## 14.3 Unpacking

``` python
name, age = ("Aarav", 21)
print(name, age)
```

## 14.4 `*args` and `**kwargs`

`*args` collects extra positional arguments into a tuple. `**kwargs`
collects extra keyword arguments into a dictionary.

``` python
def show_topics(*topics):
    for topic in topics:
        print(topic)

show_topics("Python", "APIs", "RAG")
```

``` python
def show_config(**settings):
    print(settings)

show_config(model="example-model", temperature=0.2)
```

## 14.5 Lambda functions

A lambda is a small anonymous function expression.

``` python
square = lambda number: number * number
print(square(5))
```

Use a regular `def` when logic needs explanation, multiple statements or
reuse.

## 14.6 Decorators: a first look

A decorator wraps a function to add behaviour without changing the
function's core code.

``` python
def log_call(function):
    def wrapper():
        print("Function is starting")
        function()
        print("Function has finished")
    return wrapper

@log_call
def greet():
    print("Hello")

greet()
```

Decorators are common in frameworks, including route definitions and
middleware-style functionality. Learn the basics first; advanced
decorators can come later.

## 14.7 Generators: a first look

A generator yields values one at a time rather than building the entire
result list upfront.

``` python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(3):
    print(value)
```

Generators can be useful for processing large datasets or streams.

------------------------------------------------------------------------

# 15. JSON: a key format in GenAI

JSON (JavaScript Object Notation) is a text format for representing
structured data. It is widely used in APIs.

Python's built-in `json` module converts between JSON text and Python
objects.

## 15.1 Python dictionary to JSON string

``` python
import json

student = {
    "name": "Aarav",
    "course": "GenAI",
    "active": True
}

json_text = json.dumps(student, indent=2)
print(json_text)
```

`json.dumps()` serialises a Python object into a JSON string.

## 15.2 JSON string to Python dictionary

``` python
import json

json_text = '{"name": "Aarav", "course": "GenAI"}'

data = json.loads(json_text)

print(data["name"])
```

`json.loads()` parses a JSON string into a Python object.

## 15.3 Write JSON to a file

``` python
import json

settings = {
    "model": "example-model",
    "temperature": 0.2
}

with open("config.json", "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)
```

## 15.4 Read JSON from a file

``` python
import json

with open("config.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

print(settings["model"])
```

Remember:

  Function    Purpose
  ----------- -----------------------------
  `dumps()`   Python object → JSON string
  `loads()`   JSON string → Python object
  `dump()`    Python object → JSON file
  `load()`    JSON file → Python object

JSON supports objects, arrays, strings, numbers, booleans and `null`.
Python dictionaries and lists commonly represent JSON objects and
arrays.

------------------------------------------------------------------------

# 16. APIs and HTTP fundamentals

## 16.1 What is an API?

API stands for Application Programming Interface. It defines how
software components communicate.

A web API commonly allows a client to send an HTTP request to a server
and receive an HTTP response.

Example: A Python application sends a request to a weather service and
receives weather data.

## 16.2 Client and server

-   **Client:** Initiates a request.
-   **Server:** Receives and processes the request.
-   **Request:** Includes details such as method, URL, headers and
    possibly a body.
-   **Response:** Includes a status code, headers and possibly a body.

## 16.3 Common HTTP methods

  Method     Typical purpose
  ---------- -----------------------------------
  `GET`      Retrieve data
  `POST`     Submit data or trigger processing
  `PUT`      Replace a resource
  `PATCH`    Partially update a resource
  `DELETE`   Delete a resource

## 16.4 Common status codes

  Code    Meaning
  ------- -----------------------
  `200`   OK
  `201`   Created
  `400`   Bad Request
  `401`   Unauthenticated
  `403`   Forbidden
  `404`   Not Found
  `429`   Too Many Requests
  `500`   Internal Server Error
  `503`   Service Unavailable

## 16.5 Make an HTTP request with `requests`

Install:

``` bash
python -m pip install requests
```

Example using a public test API:

``` python
import requests

url = "https://jsonplaceholder.typicode.com/todos/1"

response = requests.get(url, timeout=10)

print("Status:", response.status_code)
response.raise_for_status()

data = response.json()
print(data)
print(data["title"])
```

Important concepts:

-   `requests.get()` sends a GET request.
-   `timeout` prevents waiting indefinitely.
-   `status_code` provides the HTTP status.
-   `raise_for_status()` raises an exception for unsuccessful HTTP
    responses.
-   `response.json()` parses a JSON response into Python data.

For a POST request:

``` python
import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "Learning Python",
    "body": "Preparing for GenAI",
    "userId": 1
}

response = requests.post(url, json=payload, timeout=10)

print(response.status_code)
print(response.json())
```

This public service is for testing; it does not persist real posts.

## 16.6 API keys and environment variables

API keys are secrets. Do not hardcode them in source code or commit them
to Git.

For local development, environment variables can supply configuration.

``` python
import os

api_key = os.getenv("MY_API_KEY")

if not api_key:
    raise RuntimeError("MY_API_KEY is not configured")
```

Set a variable in macOS/Linux terminal:

``` bash
export MY_API_KEY="your-key-here"
```

Use a secrets manager or secure environment configuration in deployed
systems. Never paste real keys into public repositories, screenshots or
classroom examples.

------------------------------------------------------------------------

# 17. How Python connects to Generative AI

## 17.1 What is an LLM?

A Large Language Model (LLM) is a machine learning model trained to
process and generate language. Applications interact with models through
a provider API or a locally hosted inference service.

Python is often used to build the application around the model.

## 17.2 A simplified GenAI request flow

``` text
User
  |
  v
Python application
  |
  +--> Validate user input
  |
  +--> Build messages / prompt
  |
  +--> Send HTTP request
  |
  v
LLM provider or model server
  |
  v
Model response
  |
  v
Python parses and validates response
  |
  v
Application returns answer to user
```

## 17.3 Python concepts used in a GenAI application

  Python concept         Example use
  ---------------------- ----------------------------------------------
  Strings                Prompts and user questions
  Lists                  Conversation messages and document chunks
  Dictionaries           Message objects and API payloads
  Functions              Prompt construction and reusable model calls
  Classes                Model clients and application services
  Loops                  Processing documents and records
  Conditions             Input validation and routing
  Exceptions             Handling API and parsing failures
  Files                  Reading documents and storing outputs
  JSON                   Request and response data
  Modules/packages       Separating application responsibilities
  Virtual environments   Isolating AI dependencies

## 17.4 Build a rule-based chatbot first

Before connecting an LLM, understand the basic input-process-output
cycle.

``` python
def get_response(message):
    message = message.lower().strip()

    if "hello" in message:
        return "Hello! How can I help?"

    if "python" in message:
        return "Python is a programming language."

    if "genai" in message or "generative ai" in message:
        return "Generative AI creates content such as text and images."

    return "I do not know that yet."

while True:
    user_input = input("You: ")

    if user_input.lower().strip() in {"exit", "quit"}:
        print("Bot: Goodbye!")
        break

    print("Bot:", get_response(user_input))
```

This is a rule-based chatbot, not an LLM. It uses predefined conditions
and responses.

## 17.5 Conceptual LLM integration

An actual LLM integration follows this pattern:

``` python
def build_prompt(question):
    return f"Explain this to a beginner: {question}"

def get_llm_response(prompt):
    # An actual provider SDK or HTTP request goes here.
    # Authenticate securely, send the request,
    # handle errors, and extract the model response.
    raise NotImplementedError("Connect an LLM provider here")

question = input("Ask a question: ")
prompt = build_prompt(question)
answer = get_llm_response(prompt)

print(answer)
```

The placeholder is intentional: a real implementation depends on the
provider, SDK, model, credentials and API schema. Do not treat this
example as a working model call.

------------------------------------------------------------------------

# 18. Mini project: Python Student Assistant

Build a small command-line application that uses several concepts from
this handbook.

## Project structure

``` text
student_assistant/
├── main.py
├── assistant.py
├── storage.py
└── requirements.txt
```

This starter project uses only the Python standard library.

### `assistant.py`

``` python
def get_response(question):
    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    if "python" in question:
        return "Python is a readable, general-purpose programming language."

    if "module" in question:
        return "A module is a Python file containing reusable code."

    if "genai" in question or "generative ai" in question:
        return "Generative AI creates new content using trained models."

    return "I am a basic rule-based assistant. I do not know that answer yet."
```

### `storage.py`

``` python
from pathlib import Path

HISTORY_FILE = Path("chat_history.txt")


def save_message(role, message):
    with HISTORY_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{role}: {message}\n")


def read_history():
    if not HISTORY_FILE.exists():
        return "No conversation history found."

    return HISTORY_FILE.read_text(encoding="utf-8")
```

### `main.py`

``` python
from assistant import get_response
from storage import save_message, read_history


def main():
    print("Student Assistant")
    print("Type 'history' to view history.")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Assistant: Goodbye!")
            break

        if question.lower() == "history":
            print(read_history())
            continue

        answer = get_response(question)

        save_message("You", question)
        save_message("Assistant", answer)

        print("Assistant:", answer)


if __name__ == "__main__":
    main()
```

### Run the project

From the `student_assistant` directory:

``` bash
python3 main.py
```

### What does this project teach?

-   Modules and imports.
-   Functions.
-   Strings and conditions.
-   Loops.
-   File handling.
-   `pathlib`.
-   Separation of responsibilities.
-   The input → processing → response pattern.

**Extension challenge:** Replace the rule-based `get_response()`
function with a real LLM provider integration after learning APIs and
secure key management.

------------------------------------------------------------------------

# 19. Coding practice

Try to solve these before checking online solutions.

## Level 1 --- Fundamentals

1.  Print your name, age and learning goal.
2.  Accept two numbers and print their sum.
3.  Convert a string containing a number into an integer.
4.  Check whether a number is even or odd.
5.  Find the largest of three numbers.
6.  Print the multiplication table of a number.
7.  Calculate the sum of numbers from 1 to `n`.
8.  Count vowels in a sentence.

## Level 2 --- Data structures and functions

9.  Store five student names in a list and display them.
10. Remove duplicate values from a list using a set.
11. Create a dictionary for a student and update the marks.
12. Count word frequency using a dictionary.
13. Write a function that checks whether a number is prime.
14. Write a function that returns the factorial of a number.
15. Use list comprehension to create squares of even numbers.
16. Sort a list of dictionaries by student marks.

## Level 3 --- Files, modules and OOP

17. Create a text file and write your learning notes.
18. Read a file and count its lines.
19. Append a new entry without deleting old content.
20. Handle a missing file using `try/except`.
21. Create a module with calculator functions and import it.
22. Create a `Student` class with name and marks.
23. Demonstrate inheritance using `Person` and `Student`.
24. Create a class with a method that validates user input.

## Level 4 --- GenAI preparation

25. Convert a Python dictionary into a JSON string.
26. Parse a JSON string into a dictionary.
27. Read a JSON configuration file.
28. Send a GET request to a public test API.
29. Create a function that builds a prompt from a question.
30. Build a rule-based command-line chatbot.
31. Save chatbot conversations in a file.
32. Refactor the chatbot into separate modules.

------------------------------------------------------------------------

# 20. Debugging: how to investigate Python errors

Debugging means identifying, understanding and fixing a problem in a
program.

## 20.1 Read the traceback

Example:

``` text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    from module import math_operation
ModuleNotFoundError: No module named 'module'
```

Read the traceback from the bottom to identify the exception type and
message, then inspect the referenced file and line.

## 20.2 Common beginner errors

  Error                   Typical cause
  ----------------------- ------------------------------------------
  `SyntaxError`           Invalid Python syntax
  `NameError`             Name is not defined
  `TypeError`             Operation used with an incompatible type
  `ValueError`            Correct type, but invalid value
  `IndexError`            List index outside valid range
  `KeyError`              Dictionary key does not exist
  `ModuleNotFoundError`   Module cannot be found
  `FileNotFoundError`     File path does not exist
  `ZeroDivisionError`     Division by zero
  `IndentationError`      Incorrect indentation

## 20.3 Practical debugging checklist

1.  Read the full error message.
2.  Find the file and line number.
3.  Inspect the variables involved.
4.  Print intermediate values where useful.
5.  Check types with `type()`.
6.  Check file paths and current working directory.
7.  Reduce the problem to a small reproducible example.
8.  Fix the root cause, then run the program again.

Example:

``` python
age = input("Enter age: ")

print("Value:", age)
print("Type:", type(age))

age = int(age)

print("Next year:", age + 1)
```

------------------------------------------------------------------------

# 21. Git and project hygiene

A beginner building AI projects should also learn to keep code
organised.

Example `.gitignore`:

``` gitignore
.venv/
__pycache__/
*.pyc
.env
```

Do not commit: - Virtual environment folders. - API keys or secrets. -
Local environment files containing credentials. - Temporary files and
generated artifacts unless required.

A `requirements.txt` file records dependencies, for example:

``` text
requests
```

For reproducible projects, pin and manage dependency versions
appropriately.

------------------------------------------------------------------------

# 22. Python before GenAI: final checklist

Use this checklist to assess readiness.

-   [ ] I can run a Python script from the terminal.
-   [ ] I understand variables and basic data types.
-   [ ] I can take input and display output.
-   [ ] I understand type conversion.
-   [ ] I can use arithmetic, comparison and logical operators.
-   [ ] I can write `if`, `elif` and `else`.
-   [ ] I can use `for` and `while` loops.
-   [ ] I understand lists, tuples, sets and dictionaries.
-   [ ] I can write functions with parameters and return values.
-   [ ] I can handle common exceptions.
-   [ ] I can read, write and append to files.
-   [ ] I understand JSON and can parse it.
-   [ ] I can import my own modules.
-   [ ] I understand packages and virtual environments.
-   [ ] I can explain classes, objects and the four pillars of OOP.
-   [ ] I can make a basic HTTP request.
-   [ ] I understand how Python communicates with an LLM through an API.
-   [ ] I can build a simple rule-based chatbot.

------------------------------------------------------------------------

# 23. What comes after Python?

Once the foundations are comfortable, continue in this order:

1.  **GenAI fundamentals:** AI vs ML vs deep learning vs GenAI, LLMs,
    tokens, context windows and inference.
2.  **Prompt engineering:** System prompts, user prompts, few-shot
    prompting and structured output.
3.  **LLM APIs:** Authentication, request/response handling, streaming
    and error handling.
4.  **Embeddings:** Representing text as vectors and semantic
    similarity.
5.  **Vector databases:** Storing and retrieving embeddings.
6.  **RAG:** Chunking, retrieval, context construction and grounded
    answers.
7.  **Agents:** Tool calling, planning, state and controlled execution.
8.  **Backend development:** FastAPI, validation, authentication and
    deployment.
9.  **Evaluation and observability:** Testing outputs, tracing, latency,
    cost and reliability.

## Final takeaway

Python is not the end goal. It is the programming foundation that helps
us build, integrate, test and operate Generative AI applications.

Do not memorise every syntax example. Understand the problem each
concept solves, practise writing the code, and learn to debug it.

**Learn the concept → write the code → understand the output → solve a
problem → connect it to GenAI.**
