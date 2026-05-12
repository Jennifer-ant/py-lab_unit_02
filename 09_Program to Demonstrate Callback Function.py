#Aim: To demonstrate callback function in Python.
#Program:
def display(message):
    print("Message:", message)

def callback_function(func):
    func("Welcome to Python")

callback_function(display)
