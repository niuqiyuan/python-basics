def BMI(H,W):
    a=W/(H**2)
    return a

def judge(value):
    if value<18.5:
        return "偏瘦"
    elif value>=24:
        return "偏胖"
    else:
        return  "正常"

def factorial(n):
    a=1
    for i in range(1,n+1):
        a=a*i
    return a

while True:
    a=input("请问您需要检测自身BMI值吗？\n")
    if a=="需要":
        H=float(input("身高："))
        W=float(input("体重："))
        bmi=BMI(H,W)
        print(bmi)
        print(judge(bmi))
    else:
        break

n=int(input("阶乘的数字："))
print(factorial(n))