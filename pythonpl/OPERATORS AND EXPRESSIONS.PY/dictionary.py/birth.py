birthdays = {'sachin' : '03/14/2002','sin' : '04/14/2002','sac' : '07/14/2002'}
name = input('enter name')
if name in birthdays:
    print("he was born on:" , birthdays[name])
else:
    print("name not found")