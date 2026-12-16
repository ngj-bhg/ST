# a=1
# b=2
# c=a+b
# print(c)

# name=("农贵江")
# print(name)
# cl=("大数据一班")
# print(cl)
# o=("19")
# print(o)
# nu=("202514170135")
# print(nu)

r=int(input("输入圆的半径"))
pi=3.14159
d=r+r
s=r*r*pi
l=d*pi
print("圆的面积",s)
print("圆的周长",l)

n=int(input("请输入一个正整数:"))
sum_n=0
for i in range(1,n+1):
    sum_n+=i
print("1~%d的和为%d"%(n,sum_n))


for i in range(1, 10):
   for j in range(1, i+1):
       print("%d*%d = %-2d"%(j, i, i*j), end=" ")
   print('')

def age(n):
    if n == 1:
      c = 10
    else:
      c = age(n-1) +2
    return c
print(age(5))