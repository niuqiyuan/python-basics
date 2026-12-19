while True:
    H=float(input("身高："))
    W=float(input("体重："))
    BMI=W/(H**2)
    print(BMI)
    if BMI<18.5:
        print("偏瘦")
    elif BMI>=18.5 and BMI<24:
        print("正常")
    else:
        print("偏胖")
    A=input("用户是否还继续：")
    if A=="否":
        break
