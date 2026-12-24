def add_student(name,score):
    student[name]=score
    return student

def query_score(name):
    if name in student:
        score=student[name]
        return score
    else:
        return "未查询到该名学生的成绩"

def show_all(every):
    for i in student:
        print(f'{i},{student[i]}')

def average(mean):
    total=0
    for i in student:
        total+=student[i]
    if len(student)>=1:
        mean=total/len(student)
    else:
        mean=0
    return mean

def save(student):
    with open("scores.txt","w",encoding="utf-8") as f:
        for i in student:
            f.write(i+","+str(student[i])+"\n")

def load():
    student={}
    try:
        with open("scores.txt","r",encoding="utf-8") as f:
            for line in f.readlines():
                line=line.strip()
                parts=line.split(",")
                student[parts[0]]=float(parts[1])
    except FileNotFoundError :
        pass
    return student

print("""
==========================
      菜单
==========================
  1. 添加学生和成绩
  2. 查询学生成绩
  3. 展示全体同学成绩
  4.查看学生平均分
  0. 退出程序
==========================""")

student=load()

while True:
    choice=input("请输入选项：")
    if choice=="0":
        print("很高兴为您提供服务，下次再见")
        save(student)
        break
    elif choice=="1":
        name=input("请输入您要添加的学生：")
        try:
            score=float(input("请输入你要添加的成绩："))
        except ValueError:
            print("成绩必须是数字，请重新输入")
            continue
        if name in student:
            print("您已添加过该学生的成绩")
        else:
            add_student(name, score)
            save(student)
    elif choice=="2":
        name=input("请输入您要查询的学生姓名：")
        print(query_score(name))
    elif choice=="3":
        show_all(student)
    elif choice == "4":
        print(average(student))
    else:
        print("无效选项，请重新输入")
