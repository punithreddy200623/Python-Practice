class NegativeageException(Exception):
    pass
def stage(age):
    if age < 0 :
        raise NegativeageException('Age should not be negative')
    elif age >= 0 and age <= 13:
        print('kid')
    elif age >= 13 and age <= 20 :
        print('teen')
    elif age >= 20 and age <=50 :
        print('Young')
    else:
        print('Old')
age = int(input('enter age'))

try :
    stage(age)
except NegativeageException as e:
    print(e)