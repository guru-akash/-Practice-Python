# list comprehence
numbers = [i for i in range(1,11)]
print(numbers)

# squre numbers
square = [i**2 for i in range(1,11)]
print(square)

# with if condition
even = [i for i in range(1,11 ) if i%2==0]  
print(even)

#string
skill = ["python","java","c++","javascript"]
new_skill = [i.upper() for i in skill]
print(new_skill)

#if else 
result = ["even" if i%2==0 else "odd" for i in range(1,11)]
print(result)


