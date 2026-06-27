# Using above create a dictionary of countries and its population

world_Data = {
    "China" : 143,
    "India" : 133,
    "USA" : 100,
    "Pakistan" : 21
}
del world_Data["USA"]
for key , value in world_Data.items() :
    print(key,'==>',value)

a =world_Data.get("India",0)

print(a)

