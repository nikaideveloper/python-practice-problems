india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]

city = input("Enter the city :")

if city in india :
    print(f"{city} in India")
if city in pakistan :
    print(f"{city} in pakistan")
if city in bangladesh :
    print(f"{city} in bangladesh")
else:
    print(f"I won't be able to tell you which country {city} is in! Sorry!")