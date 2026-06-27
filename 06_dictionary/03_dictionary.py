import statistics

stocks = {
    'info': [600,630,620],
    'ril': [1430,1490,1567],
    'mtl': [234,180,160]
}

def add():
    s = input("Enter the stocks: ")
    p = input("Enter the Value : ")
    p = float(p)
    if s in stocks :
        stocks[s].append(p)
    else:
        stocks[s]= [p]

    print_all()

def print_all():
    for st,val in stocks.items() :
     avg = sum(val)/len(val)
     print(f"{st}==> {val} ==> avg : {round(avg,2)}")


def main():
    a = input("Enter add or print : ")

    if a == "add" :
        add()
    elif a == "print":
        print_all()
    else :
        print("Unsupported operation:",op)
    

main()