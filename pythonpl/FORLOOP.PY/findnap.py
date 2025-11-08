a = int(input('enter initial value'))
d = int(input('enter common difference'))
n = int(input('enter number of terms'))

for t in range(a , a + n *d ,d):
    print(t)