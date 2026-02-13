

with open("example.txt", "a+", encoding="utf-8") as f:
    print(f.tell())  # где курсор
    f.write("TEST\n")
    print(f.tell())
    f.seek(0)
    print(f.tell())