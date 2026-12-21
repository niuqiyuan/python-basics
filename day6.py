def BMI(W,H):
    result=W/(H**2)
    return result
W=float(input())
H=float(input())
def judge(value):
    if value>=24:
        return "偏胖"
    elif value<18.5:
        return "偏瘦"
    else:
        return "正常"
print(BMI(W,H))
print(judge(BMI(W,H)))
def f(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(f(5))
print(f(0))