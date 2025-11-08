noofnums = int(input('enter a number'))
psum = 0
nsum = 0
count = 0
while count < noofnums :
    n = int(input('enter n'))
    if n > 0 :
        psum = psum + n
    else:
        nsum = nsum + n
    count = count + 1
print("positive sum" , psum)
print("neg sum" , nsum)

    