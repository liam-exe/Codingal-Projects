#postitional argument
def total_bill(bill_amount,tip):
    tax=bill_amount*2/100
    total=bill_amount+tip+tax
    print("You have to pay",total)

total_bill(500,50)