def BMI(H,W):
    if H<=0 or W<=0:
        raise ValueError("身高和体重必须是>0")
    a=W/(H**2)
    return a

while True:
    Q=input("请问你需要检测自身的BMI值吗？")
    if Q=="需要":
        try:
            H = float(input("请输入你的身高："))
            W = float(input("请输入你的体重："))
            bmi=BMI(H,W)
        except ValueError as e:
            print("输入有误",e)
            continue
        except ZeroDivisionError as e:
            print("身高和体重不能是0",e)
            continue
        else:
            print("正在计算BMI值")
        finally:
            print("感谢使用本计算器")

        print(bmi)
        if bmi < 18.5:
            print("偏瘦")
        elif bmi >= 24:
            print("偏胖")
        else:
            print("正常")
    else:
        break

