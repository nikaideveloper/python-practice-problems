def shwo():
    yield 1
    yield 3
    yield 4
    yield 7


x = shwo()
b = next(x)
print(b)
print(next(x))
print(next(x))