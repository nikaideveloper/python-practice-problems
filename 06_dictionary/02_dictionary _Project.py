world_Data = {
    'china': 143,
    'india': 136,
    'usa': 32,
    'pakistan': 21
}

def add():
    country = input("Enter a country name : ")
    country = country.lower()
    if country in world_Data:
             print("Country already exist in our dataset. Terminating")
             return
    p = input("Enter population :")
    world_Data[country] = p
    print_all()

def remove():
    country = input("Enter the country name :")
    country = country.lower()
    if country not in world_Data:
        print("Country is no exit")
        return
    del world_Data[country]
    print_all()

def query():
    country = input("Enter country name : ")
    country = country.lower()
    if country not in world_Data:
        print("Country is not exit")
        return
    print(f"The population on {country} is {world_Data[country]}")

def print_all():
    for key,value in world_Data.items():
        print(key,"==>",value )


def mani():
      op=input("Enter operation (add, remove, query or print):")
      if op == "add":
        add()
      elif op == "remove":
        remove()
      elif op == "query" :
         query()
      elif op == "print":
        print_all()

mani()