x = int(input("Enter the value : "))

try :
    print(10/x)
except ZeroDivisionError :
    print("ZeroDivisionError")