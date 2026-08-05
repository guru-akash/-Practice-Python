purchase_amount = int(input('Enter your total purchased amount :',))

if (purchase_amount >= 1000):
    discount = purchase_amount * 20 / 100
    final_price = purchase_amount - discount
    print('\nFinal price :',int(final_price))
    
else:
    discount = purchase_amount * 10 /100
    final_price = purchase_amount - discount
    print('/nFinal price :',int(final_price))
