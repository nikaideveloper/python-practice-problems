# Write a function to check if a number is even or odd.

def even_fun(n):
    if n % 2 == 0:
         print("even")
    else :
        print("not even")
    
a = int(input("enter num : "))

b =even_fun(a)



# Write a function that takes 3 numbers and returns the largest.

def largest_num(a,b,c):
    if a > b and a > c :
        print("a is big")
    elif b > a and b > c :
        print("b is big")
    elif c > a and c > b :
        print("c is big")
largest_num(2,3,1)


def string_reverse(str):
    s = str[::-1]
    print(s)
string_reverse("nikhul")