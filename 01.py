print(bool(0))
print(bool(0.0))
print(bool(0j))
print(bool(None))
#只有这几个数字的值为false

print(bool(''))
print(bool('0'))
print(bool(()))
print(bool({}))
print(bool([]))



a=0.0
print(int(a))
b=0
print(float(b))

num1= 3
num2= 8
print(num1+num2)#相加
print(num1-num2)#相减
print(num1*num2)#相乘
print(num1/num2)#相除
print(num1//num2)#取整
print(num1%num2)#取余
print(num1**num2)#幂运算
#算数运算时True为1，Flase为0
print(num1 + True)#3+1
print(num1 + bool(()))#3+0

num3=3.1
print(num1+num3)#3.0+3.1
num1+=num2
print(num1)

num1-=num2
print(num1)

num1-=num2
print(num1)

num1*=num2
print(num1)

num1/=num2
print(num1)

num1//=num2
print(num1)

num1%=num2
print(num1)

num1**=num2
print(num1)

a=5
b=4
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

a=1
b=2
print(a and b)#and运算时左边为真时，输出右边，左边为假时，输出左边
print(a and 0)
print(3-3 and a)
print(a or b)#or运算时左边为真，输出左边，左边为假时，输出右边
print(b or a)
print(0 or a)
print(b or 0)
print(0 or 0)
print(not a)
print(not 0)
print(not 3-3)

my_list = [1,2,3,4,5,6,7,8]
print(7 in my_list)
my_str ="sfwhbhthfbebfrgrgth"
print("g" not in my_str)

a=1
b=2
print(id(a))
print(id(b))
print(a is b)
print(a is not b)

a = int(input("输入圆的半径"))
print(type(a))

a,b,c,d=2,3,4,5
print(a,b,c,d,sep=',')
print(a,b,c,d,sep=':')
print(a,b,c,d,sep=',',end='!')

