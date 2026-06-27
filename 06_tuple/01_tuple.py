# Create a tuple of 5 numbers and print it.
# Access the 3rd element of a tuple.
# Print the last element using negative indexing.
# Slice a tuple to get first 3 elements.
# Check if a value exists in a tuple.


my_tuple = (1,2,3,"Nikhil",12.22,True)
print("3ed", my_tuple[2])
print(my_tuple[-1])
print(my_tuple[0:3])
print(my_tuple.count(2))
if 4 in my_tuple :
    print("yes")
else :
    print("no")


# Create a tuple and count how many times a number appears.
# Find the index of a specific value in a tuple.
# Convert a tuple into a list and add an element.
# Convert the list back to tuple.
# Loop through a tuple and print all elements.

my_data_tuple = (1,3,34,34,66,65,44,34)
print(my_data_tuple.count(34))
print(my_data_tuple.index(44))
my_list = list(my_data_tuple)
my_list.append(22)
print(my_list)
my_conv_list_into_tuple = tuple(my_list)
print(my_conv_list_into_tuple)

for t in my_conv_list_into_tuple :
    print(t)

#  Create a tuple of numbers and print only even numbers.
# Find the maximum and minimum value in a tuple.
# Count total elements in a tuple without using len().

my_even_tuple = (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)

for x in my_even_tuple :
    if x % 2 == 0 :
        print(x , "is even")

print(max(my_even_tuple))
print(min(my_even_tuple))



count = 0
for i in my_even_tuple:
    count += 1
print(count)
print(len(my_even_tuple))
    

# Create a tuple of student names and:
# Print all names
# Check if a name exists
# Create a tuple of marks:
# Find average marks
# Print marks above average


my_student = ("ram","sham","om","sanket","rushi")

for a in my_student:
    print("student name", a)

if "ram" in my_student:
    print("ram is exite")
else:
    print("ram is not exit")


marks = (85, 92, 45, 78, 90, 60, 88)

# 2. Find average marks
average = sum(marks) / len(marks)
print(f"Average Marks: {average:.2f}")

# 3. Print marks above average
print("Marks above average:")
for mark in marks:
    if mark > average:
        print(mark)


data = ((1,2), (3,4), (5,6))

for b in data:
    for c in b :
        print(c)

countries = ("china", "india", "usa", "pakistan")
population = (143, 136, 32, 21)

for i in range(len(countries)):
    print(f"{countries[i]}: {population[i]} crore")