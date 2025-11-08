work_hours = [int(x) for x in input('Enter hours per day in entire week,separate by space').split()]
wage = int(input('enter hourly wages'))
total = sum(work_hours)
salary = wage * total
print("salary is" ,salary)