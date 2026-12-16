'''age=int(input("输入年龄"))
if age >=18:
    print("进入网吧")
print("回去")


cj=int(input("输入你的成绩"))
if 90<=cj<=100:
    print("")
elif 80<=cj<90:
    print("")
elif 70<=cj<80:
    print("")
elif 60<=cj<70:
    print("")
elif cj<60:
    print("")

sex=input("输入性别:")
age=int(input("输入年龄:"))
if sex=="男":
   if age>=22:
       print("可以结婚")
   else:
       print("不可以")
elif sex=="女":
    if age>=18:
        print("可以结婚")
    else:
        print("不可以")
else:
    print("输入错误")
'''



n=int(input("输入一个整数："))
fact=1#
i=1#初始值
while i<=n:
    fact=fact*i
    i=i+1
print(fact)

# 题目要求：编写程序，让学生输入姓名、邮箱、课程名称和兴趣方向，然后对这些字符串进行规范化处理并生成一张课程报名信息卡。
#
# 例如输入：
#
# 请输入姓名：zhang san
# 请输入邮箱：ZHANGSAN@QQ.COM
# 请输入课程名称：python programming
# 请输入兴趣方向（使用逗号分隔）：Python,Data Analysis,AI
#
# 程序需要完成：
# 1、统计姓名长度；
# 2、将课程名称转换为标题格式；
# 3、将邮箱统一转换成大写；
# 4、查找邮箱中 @ 的位置；
# 5、使用 ord() 查看姓名第一个字符对应的Unicode编码；
# 6、将课程名称中的 Python 替换为 Python 3；
# 7、使用 split() 将兴趣方向拆分；
# 8、使用 join() 将兴趣方向重新使用 " | " 拼接；
# 9、使用字符串运算符完成信息组合和分隔线输出。


n
# 1. 获取用户输入
name = input("请输入姓名：")
email = input("请输入邮箱：")
course = input("请输入课程名称：")
hobby = input("请输入兴趣方向（使用逗号分隔）：")

# 1.统计姓名长度
name_len = len(name)
# 2.课程转标题格式（每个单词首字母大写）
course_title = course.title()
# 3.邮箱转大写
email_upper = email.upper()
# 4.查找@符号的索引位置
at_pos = email.find('@')
# 5.姓名第一个字符的Unicode编码
first_char_code = ord(name[0])
# 6.课程名称中Python替换为Python 3
course_replace = course_title.replace("Python", "Python 3")
# 7.split拆分兴趣方向
hobby_list = hobby.split(',')
# 8.用 | 拼接
hobby_join = " | ".join(hobby_list)

# 9.信息组合 + 分隔线输出
line = "-" * 50  # 分隔线
print(line)
print(f"姓名：{name}，姓名长度：{name_len}")
print(f"姓名首字符 {name[0]} 的Unicode编码：{first_char_code}")
print(f"原邮箱：{email}，邮箱大写：{email_upper}，@的位置：{at_pos}")
print(f"课程标题格式：{course_title}，替换后课程：{course_replace}")
print(f"兴趣拆分结果：{hobby_list}")
print(f"兴趣拼接结果：{hobby_join}")
print(line)456



