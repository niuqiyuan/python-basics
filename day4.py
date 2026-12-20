A=input("请输入：")
x=0
y=0
for i in A:
    if i == " ":
        x+=1
    if i.isalpha():
        y+=1
print(f"有{y}个字母")
print(f"有{x}个空格")