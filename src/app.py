def greet(name):
    return f"Hello {name}, welcome to git training"

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a, b):
    return a ** b

user_name = "Aasif"

print(greet(user_name))
print("sum:", add(10,50))
print("Multiplication:", multiply(10, 20))
print("Division:", divide(20, 5))
a, b = 2, 3
print("Power:", power(a, b))  # a=2, b=3

print(greet("Professor"))
print(greet("Data Analyst"))
