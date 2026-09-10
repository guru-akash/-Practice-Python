#write the file
with open('student.txt', 'w') as file:
    file.write('Name : Guru Akash \n')
    file.write('Course : python \n')
    file.write('Age : 22 \n')

#read the file
with open('student.txt','r') as file:
    current = file.read()

    print('Student Detail :')
    print(current)

#append the file
with open('student.txt', 'a') as file:
    file.write('status : learning \n')

#read again
with open('student.txt', 'r') as file:

    print('Update Student Detail :')
    print(file.read())     
