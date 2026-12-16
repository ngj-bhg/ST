#1.个人信息输出
#题目要求:从键盘输入姓名、年龄、身高，然后按照指定格式输出个人信息。
name=input("输入姓名")
age=int(input("输入年龄"))
height=float(input("输入身高"))
print("姓名：",name)
print("年龄：",age,"岁")
print("身高：",height,"米")
#print("姓名：",name,"\n年龄:",age,"岁","\n身高:",height)
#2.两个整数的基本运算
#题目要求:输入两个整数，分别计算它们的和、差、积、商和余数。
a=int(input("输入第一个数"))
b=int(input("输入第二个数"))
he=a+b
cha=a-b
ji=a*b
shang=a/b
yu=a%b
print(f"he:{he}")
print(f"cha:{cha}")
print(f"ji:{ji}")
print(f"shang:{shang}")
print(f"yu:{yu}")
#3.摄氏温度转换为华氏温度
#题目要求:输入一个摄氏温度，根据下面的公式计算华氏温度:
#95F=Cx+32
cw=int(input("输入摄氏温度"))
fw=cw*1.8+32
print(f"fw:{fw}")
#4.长方形面积和周长
#:输入长方形的长度和宽度，计算并输出长方形的面积和周长。
chang=float(input("输入长方形的长度"))
kuan=float(input("输入长方形的宽度"))
s=chang * kuan
print(f"s:{s}")
c=2*(chang+kuan)
print(f"c:{c}")
#5.计算学生平均成绩
#题目要求:输入一名学生的语文、数学、英语三门课程成绩，计算总成绩和平均成绩。
# 输入三门成绩，转成数字
chinese = float(input("请输入语文成绩："))
math = float(input("请输入数学成绩："))
english = float(input("请输入英语成绩："))
total = chinese + math + english
avg = total / 3
print(f"总成绩：{total}")
print(f"平均成绩：{avg}")
avg_round = round(avg, 2)
print(f"平均成绩：{avg_round}")
#6.商品结算程序
#题目要求:某商品的单价和购买数量由用户输入，请计算商品总价。再输入用户实际支付的金额，计算应找回
#多少钱。
price = float(input("请输入商品单价："))
num = int(input("请输入购买数量："))
pay = float(input("请输入支付金额："))
total = price * num
change = pay - total
print(f"商品总价：{total}元")
print(f"支付金额：{pay}元")
print(f"应找零：{change}元")






