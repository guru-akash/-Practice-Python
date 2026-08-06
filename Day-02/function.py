#Create a function named greet() that prints *"Welcome to Python"*
def greet():
    print("\nWelcome to Python")

greet()

print('\n-------------------\n')

#Create a function student(name) that accepts a student's name as a parameter and prints:
def student(name):
    print('hello',name)

student('Guru')

print('\n-------------------\n')

#Create a function add(a, b) that returns the sum of two numbers and print the returned value.
def addition(a,b):
    print(f'added to number : {a + b}')

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

addition(a,b)

print('\n-------------------\n')

#Create a function student_details(name, age, department) using *multiple parameters*. Print all the details in a formatted way.
def student_details(name, age, department):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Department: {department}")

student_details('Guru', 22, 'Computer Science')

print('\n-------------------\n')

#Create a function student_result(name, mark1, mark2, mark3).
def student_result(name, mark1, mark2, mark3):
    total_marks = mark1 + mark2 + mark3
    average_marks = total_marks / 3
    average_marks = int(average_marks)
    if mark1 >= 50 and mark2 >= 50 and mark3 >= 50:
        print(f"{name} has passed with an average of {average_marks}")
    else:
        print(f"{name} has failed with an average of {average_marks}") 
    return average_marks

name = input("Enter student's name: ")
mark1 = int(input("Enter mark 1: "))
mark2 = int(input("Enter mark 2: "))
mark3 = int(input("Enter mark 3: "))

student_result(name, mark1, mark2, mark3)

print('\n-------------------')




