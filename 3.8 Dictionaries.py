user = {
    "name": "Alice",
    "age": 30,
    "is_active": True
}

# Or using dict()
player = dict(name="Alice", age=30)

print(user)
print(player)


print(user["name"])           # Alice
print(user.get("age"))      # None (no error if key is missing)

if "name" in user:
    print("Name exists")
print("----------")

for key, value in user.items():
    print(f"{key}: {value}")
print("----------------------------")
print(user.items())