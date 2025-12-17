#Creating a List

#fruits1 = ["apple", "banana", "cherry"]
numbers = list(range(5))  # [0, 1, 2, 3, 4]
#empty = []
#print(fruits1, numbers,empty)
#Accessing Items

fruits = ["apple", "banana", "cherry"]
#print(fruits[0])     # "apple"
#print(fruits[-1])    # "cherry" (last item)

fruits.append("orange")
fruits.remove("banana")
fruits.pop()
fruits.index("apple")

for fruit in fruits:
    print(fruit)
print(fruits.index("apple"))
numbers.sort()
print(numbers)
new_list = fruits.copy()
print(new_list)