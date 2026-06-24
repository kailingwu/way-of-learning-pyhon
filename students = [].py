students = []
def add_student(name, age, score):
 student = {
      "name" : name,
      "age" : age,
      "score" : score
           }
 students.append(student)
 file = open("students.txt", "a")
 file.write(name + "," + str(age) + "," + str(score) + "\n")
 file.close()
def delete_student(name):
            for student in students:
                        if student["name"] == name:
                              students.remove(student)
                              save_students()
                              return True
            return False
def show_student():
            return students
def save_students():
            file = open("students.txt","w")
            for student in students:
                  file.write(student["name"] + "," + str(student["age"]) + "," + str(student["score"]) + "\n")
            file.close()
def load_student ():
            file = open("students.txt", "r")
            for line in file:
                  line = line.strip()
                  if not line:
                         continue
                  data = line.split(",")
                  if len(data) !=3:
                         print("跳过异常数据", line)
                         continue
                  name = data[0]
                  age = int(data[1])
                  score = int(data[2].strip())
                  student = {
                        "name": name,
                        "age": age,
                        "score" : score
                  }
                  students.append(student)
            file.close()
load_student()
def update_student(name, new_score, new_age):
      found = False
      for student in students:
            if student["name"] == name:
                  student["score"] = new_score
                  student["age"] = new_age
                  save_students()
                  found = True
                  break
      if found == False:
                  print("暂无该学生")
def average_score():
       total = 0
       for student in students:
              total += student["score"]
       average = total / len(students)
       print("平均分:", average)
def max_score():
      if len(students) ==  0:
              print("暂无学生信息")
              return
      max_score = 0
      top_student = ""
      for student in students:
             if student["score"] > max_score:
                  max_score = student["score"]
                  top_student = student["name"]
      print("最高分:", max_score)
      print("保持者:", top_student)
def rank_students():
      if len(students) ==0:
              print("暂无学生信息")
              return
      sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
      last_score = None
      rank = 0
      for i, student in enumerate(sorted_students):
            if student["score"] != last_score:
                  rank = i + 1
                  last_score = student["score"]
            print(rank, student["name"], student["score"])
while   True:
      print("1.查看学生")
      print("2.增加学生")
      print("3.退出系统")
      print("4.删除学生")
      print("5.修改学生")
      print("6.显示最高分的学生")
      print("7.显示学生排名")
      print("8.算出班级平均分")
      choice = input ("请输入你的选择")
      if choice == "1":
             for student in show_student():
                  print("姓名:", student["name"], "年龄:", student["age"], "成绩:", student["score"])
             if len(students) == 0:
                  print("暂无学生信息")
             else:
                  show_student()
      elif choice == "2":
             name = input("请输入学生名字:")
             age = int(input("请输入学生年龄:"))
             score = int(input("请输入学生成绩:"))
             add_student(name, age, score)
      elif  choice == "3": break
      elif choice == "4":
            name = input("请输入要删除学生的名字")
            if delete_student(name):
                  print("删除成功")
            else:
                  print("暂无该学生")
      elif choice == "5":
            name = input("请输入要修改学生的名字")
            new_score = int(input("请输入新的成绩"))
            new_age = int(input("请输入新的年龄"))
            if update_student(name, new_score, new_age):
                   print("找到该学生")
            else:
                   print("暂无该学生")
      elif choice == "6":
            max_score()
      elif choice == "7":
            rank_students()
      elif choice == "8":
            average_score()
      else:
            print("输入错误请重新输入")