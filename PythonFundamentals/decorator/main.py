def greet():
    print("Hola!!")

my_func = greet()

my_func()

def wrapper():
    print("Before func exec")
    greet()
    print("After func exec")


wrapper()
