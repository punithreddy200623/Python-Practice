numofnums = int(input("enter no of nos"))
count = 0
max = int(input('enter a max'))
while count < numofnums - 1 :
    n = int(input('enter n'))
    if n > max :
      max = n
    count = count + 1
print("max no is" , max)