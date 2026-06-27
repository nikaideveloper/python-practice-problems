# Write a program that asks user to enter two cities and it tells you if they both are in same country or not. For example if I enter mumbai and chennai, it will print "Both cities are in India" but if I enter mumbai and dhaka it should print "They don't belong to same country"

india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]


a = input("Enter one :")
b = input("Enter Tow :")

if a and b in india :
    print("Both cities are in India")
elif a and b in pakistan :
    print("Both cities are in pakistan")
elif a and b in bangladesh :
    print("Both cities are in bangladesh")
else :
    print("They don't belong to same country")