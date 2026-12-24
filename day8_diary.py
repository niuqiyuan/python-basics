line = input("今天写了什么？")

with open("test.txt", "a", encoding="utf-8") as f:
    f.write(line + "\n")

with open("test.txt", "r", encoding="utf-8") as f:
    print(f.read())
