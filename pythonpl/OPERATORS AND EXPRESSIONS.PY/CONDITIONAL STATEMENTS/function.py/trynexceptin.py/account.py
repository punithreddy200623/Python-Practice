class AccountbalanceException(Exception):
    pass
balance = 12000
def withdraw(amount):
    global balance
    if balance - amount < 5000 :
        raise AccountbalanceException('NO MIN BALANCE')
    else :
        balance = balance - amount 
        print('remaining balance is', balance)
amount = int(input('enter the ammount'))
try :
    withdraw(amount)
except AccountbalanceException as e :
    print(e)