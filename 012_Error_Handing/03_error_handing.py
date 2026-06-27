try:
    with open("file.txt",'r') as f:
        print(f.read())
    m = "Hii"
    print(m)
    li = [11,112,23,232,34]
    print(len(li))
    print(li[4])
    a = int("h")

except FileNotFoundError:
    print("File not found")
except NameError :
    print("Name is not defined")
except IndexError :
    print("list index out of range")
except Exception as e:
    print(e)