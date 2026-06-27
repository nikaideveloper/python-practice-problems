# 1. In Feb, how many dollars you spent extra compare to January?

expenses = [2000,2100,3000,5000,4000]

extra_spent = expenses[1] - expenses[0]

print("extra_spent" , extra_spent)


# 2. Find out your total expense in first quarter (first three months) of the year.

total_expense = expenses[0] + expenses[1] + expenses[2]

print("total_expense" , total_expense)

# 3. Find out if you spent exactly 2000 dollars in any month

spent_exactly = 3900 in expenses

print(spent_exactly)

# 4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list

expenses.append(7000)
print(expenses)

# 5. You returned an item that you bought in a month of April and
# got a refund of 200$. Make a correction to your monthly expense list
# based on this

expenses[3] = expenses[3] - 200

print(expenses)
