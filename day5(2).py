prices={
    '苹果':5,
    '香蕉':3,
    '牛奶':4,
    '面包':6,
    '鸡蛋':2,
    '西瓜':8
}
for i in range(0,int(input("您要添加几件商品："))):
    name=input("商品名：")
    money=int(input("定价："))
    prices[name]=money
for i in prices:
    print((f"{i}:{prices[i]}元"))