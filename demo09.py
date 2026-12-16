'''n=int(input("输入你需要的阶乘："))
i=1
fact=1#存储累积
while i<=n:
    fact=fact*i
    i=i+1
print(fact)


n=int(input("输入你需要累加的数："))
i=1
sum=0
while i<=n:
    sum=sum+i
    i=i+1
print(sum)'''
d = 88
while True:
    i=int(input("请输入一个数: "))
    if i==d:
        print("猜对")
        break
    elif i>d:
        print("猜大了")
    else:
        print("猜小了")