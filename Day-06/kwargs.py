def student(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")

student(name="John",age=25,course="Python")