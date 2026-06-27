result = ["heads","tails","tails","heads","tails","heads","heads","tails","tails","tails"]

# Using for loop figure out how many times you got heads

count = 0

for i in result :
    if i == "heads":
        count += 1

print(count)


# Print square of all numbers between 1 to 10 except even numbers

for a in range(1,11):
    s = a * a 
    print( a , "==>", s)

for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i*i)

# Your monthly expense list (from Jan to May) looks like this,

month_list = ["January", "February", "March", "April", "May"]
expense_list = [2340, 2500, 2100, 3100, 2980]

e = int(input("Enter the expense"))
m = -1
for a in range(len(expense_list)):
    if e == expense_list[a] :
        m = a
        break

if m!= -1:
    print(f'You spent {e} in {month_list[m]}')
else:
    print(f'You didn\'t spend {e} in any month')