student = {}
for i in range(3):
    name = input('enter name')
    roll = int(input('enter a roll'))
    dept = input('enter a dept')
    student[name] = {'roll': roll ,'dept': dept, 'name': name} 
print(student)   
    