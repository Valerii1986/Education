x = int(input())
if x > 5:
    print("x is greater than 5")
elif x == 5:
    print("x is equal to 5")
else:
    print("x is less than 5")
# Output: x is greater than 5
print("QQQQQQQQQQQQQQQQQQQQQQQQQ")
for i in range(3):
    print(i)# Output:
#  0
#  1
#  2
x = 0
print("QQQQQQQQQQQQQQQQQQQQQQQQQ")
while x < 3:
    print(x)
    x += 1
# Output:
#  0
#  1
#  2
print("QQQQQQQQQQQQQQQQQQQQQQQQQ")
for i in range(5):
    if i == 3:
        break
    print(i)
# Output:
#  0
#  1
#  2
print("QQQQQQQQQQQQQQQQQQQQQQQQQ")

for i in range(5):
    if i == 2:
        continue
    print(i)
# Output:
#  0
#  1
#  3
#  4
print("QQQQQQQQQQQQQQQQQQQQQQQQQ")
for i in range(3):
    pass  # Does nothing