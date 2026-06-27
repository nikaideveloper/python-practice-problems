li = [11,22,3,5,6,78]
it = iter(li)
print(it.__dir__())
print(next(it))

for i in it :
    print(i)