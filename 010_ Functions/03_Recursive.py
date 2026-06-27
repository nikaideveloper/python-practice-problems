def factorial(n):
    if n == 1:              # Base case
        return 1
    else:
        return n * factorial(n - 1)   # Recursive call

print(factorial(5))


# factorial(5)
# = 5 * factorial(4)
# = 5 * 4 * factorial(3)
# = 5 * 4 * 3 * factorial(2)
# = 5 * 4 * 3 * 2 * factorial(1)
# = 5 * 4 * 3 * 2 * 1
# = 120


# Lambda Function (Anonymous Function)
# 🧠 What is Lambda?

# 👉 A small one-line function without name

square = lambda x: x * x
print(square(5))


add = lambda a, b : a+b

print(add(1,2))
