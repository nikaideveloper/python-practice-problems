# Create a set of 5 numbers and print it
# Add a new element to a set
# Remove an element using:
# remove()
# discard()
# Check if an element exists in a set
# Find the length of a set


my_set = {1,2,5,6,4,8}
print(my_set)
print(type(my_set))
my_set.add(9)
print(my_set)
my_set.remove(1) # show eorro if value is not exite
print(my_set)
my_set.discard(2) # not show eorr
print(my_set)

instagram_users = {"ram", "shyam", "rahul"}
facebook_users = {"rahul", "amit", "ram"}

print(instagram_users & facebook_users) # common
print(instagram_users | facebook_users) # all users
print(instagram_users - facebook_users) # only instagram

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print("Original sets:")
print(set1)
print(set2)
print("Difference of set1 and set2 using difference():")
print(set1.difference(set2))
print("Difference of set2 and set1 using difference():")
print(set2.difference(set1))
print("Difference of set1 and set2 using - operator:")
print(set1 - set2)
print("Difference of set2 and set1 using - operator:")
print(set2 - set1)