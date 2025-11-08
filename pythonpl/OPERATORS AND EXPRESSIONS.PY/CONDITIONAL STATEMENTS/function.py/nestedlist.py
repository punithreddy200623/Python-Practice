def flatten(L):
    for e in L :
        if hasattr(e ,'__iter__'):
            yield from flatten(e)
        else:
            yield e
f = flatten([1,2,3,[4,56,[7,8],9]])
print(next(f))
print(next(f))
print(next(f))
print(next(f))
print(next(f))
print(next(f))
print(next(f))
print(next(f))
