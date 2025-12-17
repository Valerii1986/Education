#Changing Case

name = "Alice"
print(name.lower())  # 'alice'
print(name.upper())  # 'ALICE'
print(name.capitalize())  # 'Alice'
print(name.title())  # 'Alice'
#Trimming and Stripping

text = "  hello world  "
print(text.strip())  # 'hello world'
print(text.lstrip())  # 'hello world  '
print(text.rstrip())  # '  hello world'
#Replacing and Splitting

text = "QA automation is fun"
print(text.replace("fun", "important"))  # 'QA automation is important'

print(text.split())  # ['QA', 'automation', 'is', 'fun']
#Searching and Checking

email = "user@example.com"
print(email.startswith("user"))  # True
print(email.endswith(".com"))  # True
print("@" in email)  # True
#Joining Strings

words = ["QA", "automation", "rocks"]
print(" ".join(words))  # 'QA automation rocks'
#String Formatting

name = "Alice"
age = 30

print(f"{name} is {age} years old.")  # f-strings (Python 3.6+)
print("{} is {} years old.".format(name, age))  # .format()