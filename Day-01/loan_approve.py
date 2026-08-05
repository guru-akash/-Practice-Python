
age = int(input('Enter your age :'))
salary = int(input('Enter your Salary :'))
credit_score = int(input('Enter your credit Score :'))
year_of_experience = int(input('Enter your year of experience :'))

if (age >= 21) and (salary >= 30000) and (credit_score >= 7) and (year_of_experience >= 2):
    print("loan is approved")

else:
    print("loan is not approved")
