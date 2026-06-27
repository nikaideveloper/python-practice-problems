# Q1: Extract "Python" from "I love Python programming"
text = "I love Python programming"
result = text[7:13]
print(result)  # Output: Python

# Q2: Count number of 'a' in "banana"
word = "banana"
count = word.count('a')
print(count)  # Output: 3

# Q3: Reverse a string
text = "hello"
reversed_text = text[::-1]
print(reversed_text)  # Output: olleh

# Q4: Check if string starts with "Hello"
greeting = "Hello World"
print(greeting.startswith("Hello"))  # Output: True

# Q5: Convert "hello-world" to "HELLO_WORLD"
text = "hello-world"
result = text.upper().replace("-", "_")
print(result)  # Output: HELLO_WORLD