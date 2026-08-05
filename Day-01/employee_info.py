from datetime import datetime

employee_name = input("\nEnter Employee Name: ")
monthly_salary = float(input("Enter Monthly Salary: "))
year_of_join = int(input("Enter the Joined Year:"))

#years_of_experience = int(input("Enter Years of Experience: "))

LPA = int(monthly_salary*12)

current_year = datetime.now().year
This_company_experience = int(current_year - year_of_join) 


print("Employee Name:", employee_name,type(employee_name))
print("LPA:", LPA,type(LPA))
#print("Years of Experience:", years_of_experience,type(years_of_experience))
print("Total Year of experience:",This_company_experience,type(This_company_experience))
