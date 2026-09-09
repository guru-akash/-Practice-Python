def student(name, *skill, **details):
    print(name + " is a student")
    print("Skills:", skill)
    print("Details:", details)

student("John", "Python", "Java", age=25, course="Python")
