pin = 1234

balance = 2000

options = ['cash withdraw','cash deposite','balance Inquery']
user_pin = int(input("Enter the PIN :",))

if pin == user_pin:
    print(options)
    select = int(input("\nselect the option (1-3) :"))
    select -= 1
    if (options[select] == options[0]):
        cash_withdraw = int(input('/nEnter the withdraw amount :'))
        if cash_withdraw <= balance:
            print ('cash withdraw sucessfully')
            balance += cash_withdraw
            
        else:
            print('your value is high')
            
    elif (options[select] == options[1]):
        cash_deposite = int(input('/nEnter the deposite amount :'))
        balance += cash_deposite
        
    elif (options[select] == options[2]):
        print(balance)
else:
    print('PIN is incorrect')
    
