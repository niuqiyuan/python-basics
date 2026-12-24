def BMI(H,W):
    a=W/(H**2)
    return a

while True:
    Q=input("请问你需要检测自身的BMI值吗？")
    if Q=="需要":
        H = float(input("请输入你的身高："))
        W = float(input("请输入你的体重："))
        bmi=BMI(H,W)
        print(bmi)
        if bmi < 18.5:
            print("偏瘦")
        elif bmi >= 24:
            print("偏胖")
        else:
            print("正常")
    else:
        break

