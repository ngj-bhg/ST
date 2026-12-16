'''#闰年规则:
#题目要求:输入一个年份，判断该年份是否为闰年。
#能被400整除，是闰年;能被4整除但不能被100整除，也是闰年;
#其他情况不是闰年。
n=int(input("输入一个年份:"))
if n%400==0:
   print("是闰年")
elif n%4==0 and n%100!=0:
    print("是闰年")
else:
    print("不是闰年")
#题目要求:使用for循环输出1~100中所有能够被3整除的整数，并计算这些数的总和。
sum=0
for i in range(1,101):
    if i%3==0:
        print(i)
        sum+=i
print("总和：",sum)
#题目要求:从100开始依次判断整数，找出第一个能够同时被7和11整除的数。找到之后立即停止循环。
for i in range(100,):
    if i%7==0 and i%11==0:
        print(i)
#题目要求:使用两层for循环输出九九乘法表。
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{i}*{j}={i*j}",end="   ")
    print()
#回文数指的是从左向右读与从右向左读都相同的数，例如，数字 1221 从左向右读和从右向左读都是1221，所以1221 就是一个回文数。编写程序判断用户输入的4位整数是否为回文数。
num=int(input("输入一个四位数："))
a=num//1000
b=num//100%10
c=num//10%10
d=num%10
if a==d and b==c:
    print("是回文数")
else:
    print("不是回文数")'''

count = 0
while count < 3:
    password = input("请输入密码: ")
    if password == "123456":
        print("登录成功！")
        break
    else:
        count = count + 1
        print("密码错误")
        if count < 3:
            print("你还有", 3 - count, "次机会")
        else:
            print("密码超限，请联系管理员")

if count < 3:
    balance = 5000.00
    while True:
        print("=" * 30)
        print("ATM自主服务")
        print("=" * 30)
        print("1.查询余额")
        print("2.存款")
        print("3.取款")
        print("0.退出系统")
        print("=" * 30)

        choice = input("选择业务: ")

        if choice == "1":
            print(f"当前余额为{balance:.2f}元")
        elif choice == "2":
            money = int(input("请输入存款金额: "))
            balance += money
            print(f"存款成功，当前余额为{balance:.2f}元")
        elif choice == "3":
            money = int(input("请输入取款金额: "))
            if money > balance:
                print("余额不足！")
            else:
                balance -= money
                print(f"取款成功，当前余额为{balance:.2f}元")
        elif choice == "0":
            print("感谢使用，再见！")
            break







