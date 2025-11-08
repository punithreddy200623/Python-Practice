L1 = ['A',"B",'C','D','A','B','C']
result = []
for item in L1:
    if item not in result :
        result.append(item)
        count1 = L1.count(item)
        result.append(count1)
print(result)
