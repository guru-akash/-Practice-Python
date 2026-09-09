try :
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a / b
    
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Invalid input. Please enter a valid number.")

else :
    print("Result:", result)

finally :
    print("Execution completed.")