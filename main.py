import datetime
"""
def say_hello():
    name = input("Enter your first name:")
    print(f"Welcome, {name}")
say_hello()
"""

"""  
def say_hello():
    name = input("Enter your first name:")
    hour = datetime.datetime.now().hour
    greeting = ""

    if hour <12:
        greeting = "Good morning"
    elif hour <18:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    print(f"{greeting}, {name}")
say_hello()
"""

"""
def get_greeting():
    hour = datetime.datetime.now().hour

    if hour <12:
        return "Good morning"
    elif hour <18:
        return "Good afternoon"
    else:
        return "Good evening"
def say_hello():
    name = input("Enter your first name:")
    greeting = get_greeting()

    print(f"{greeting}, {name}")
say_hello()
"""

"""
hour = datetime.datetime.now().hour
name = input("Enter your first name:")

def get_greeting(daytime):
    if daytime <12:
        return "Good morning"
    elif daytime <18:
        return "Good afternoon"
    else:
        return "Good evening"
def say_hello(daytime, first_name):
    greeting = get_greeting(daytime)

    print(f"{greeting}, {first_name}!")
say_hello(hour, name)
"""

from hello import say_hello
hour = datetime.datetime.now().hour
name = input("Enter your first name:")
say_hello(hour, name)