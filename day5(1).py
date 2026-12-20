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
    print(f"{i}:{prices[i]}元")
input("按回车查看购物清单：")
shopping=[]
cost=0
print("""
==========================
      我的购物清单
==========================
  1. 添加商品
  2. 删除商品
  3. 查看清单
  0. 退出程序
==========================""")
while True:
    choice=input("请输入选项：")
    if choice=="0":
        print("很高兴为您提供服务，下次再见")
        break
    elif choice=="1":
        name=input("请输入您要添加的商品：")
        if name in prices:
            shopping.append(name)
            cost = cost + prices[name]
            print(f"已添加：{name}:{prices[name]}")
        else:
            print("此商品已售罄")
    elif choice=="2":
        name=input("请输入您要删除的商品：")
        if name in shopping:
            shopping.remove(name)
            cost=cost-prices[name]
            print(f"已删除：{name}:{prices[name]}")
        else:
            print("清单里未添加此商品")
    elif choice=="3":
        if len(shopping)==0:
            print("清单是空的")
        else:
            print("当前清单中有：")
            for i in shopping:
                print(f"-{i}-")
            print(f"总计：{cost}")
    else:
        print("无效选项，请重新输入")
