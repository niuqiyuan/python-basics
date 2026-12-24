def add(shop,price):
    shopping.append(shop)
    prices[shop]=price

def delete(shop):
    shopping.remove(shop)
    del prices[shop]

shopping=[]
prices={}
print("""
===== 购物清单 =====
1. 添加商品
2. 删除商品
3. 查看清单
0. 退出
""")
while True:
    a=input("请输入选项：1.添加 2.删除 3.查看 0.退出")
    if a=="1":
        shop=input("请输入您选择的商品")
        price=float(input("请输入您选择的商品价格"))
        if shop in shopping:
            print("您已添加过此商品")
        else:
            add(shop,price)
    elif a=="2":
        shop=input("请输入你要删除的商品")
        if shop in shopping:
            delete(shop)
        else:
            print("未添加")
    elif a=="3":
        total = 0
        for i in prices:
            total += prices[i]
            print(f"{i}:{prices[i]}")
        print(total)
    elif a=="0":
        break
    else:
        print("无效选项，请输入0-3")
