try :
    f = open("file.txt",'r')
    print(f.read())

except Exception as e:
    print(e)
else :
    print("Data read Suncfully")
finally :
    print("Done...")