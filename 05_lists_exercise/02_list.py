heros=['spider man','thor','hulk','iron man','captain america']

# 1. Length of the list

print("length of list", len(heros))


# 2. Add 'black panther' at the end of this list

heros.append("black panther")

print(heros)

# 3. You realize that you need to add 'black panther' after 'hulk',
# so remove it from the list first and then add it after 'hulk'

heros.remove("black panther")
heros.insert(3,"black panther")
print(heros)

# 4. Now you don't like thor and hulk because they get angry easily :)
#    So you want to remove thor and hulk from list and replace them with doctor strange (because he is cool).
#    Do that with one line of code.

# heros.remove('thor')
# heros.remove('hulk')
# heros.insert(1,"doctor")
# heros.insert(2,"strange")
# print(heros)

heros[1:3]=['doctor strange']
print(heros)

# 5. Sort the heros list in alphabetical order (Hint. Use dir() functions to list down all functions available in list)

heros.sort()
print(heros)

for li in heros:
    print(li)


list_even = [a for a in range(1,11) if a % 2 == 0]
print(list_even)


# Q3: Find the maximum and minimum in a list
nums = [45, 12, 78, 34, 89]

print(max(nums))
print(min(nums))

# Q4: Reverse a list
my_list = [1, 2, 3, 4, 5]
my_list.reverse()
print(my_list)

# Q5: Combine two lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]

list3 = list1 + list2
print(list3)