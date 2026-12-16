'''def my_max(x,y):
    if x > y:
        print("x是最大值")
    else:
        print("y是最大值")

def my_max1(x,y):
    if x<y:
        print("x是最小值")
    else:
        print("y是最小值")'''
def print_xinghao():
    for i in range(1,6):
        print('*'*i)
print_xinghao()
#有无return
#函数的定义,在函数体中无return
#调用的时候不需要额外的变量,函数吗(实参列表)
#函数的定义,在函数体中有return,不仅终止函数,还会带回来一个值,1,23,5,674,
#在调用的时候需要一个变量来存放return带回来的值
def print_triggle():
    for i in range(5):
        for j in range(i+1):
            print("*",end=" ")
        print()
print_triggle()
#定义一个函数，可以随机打印n行的直角三角形
import random
def print_random_triangle():
    n=random.randint(1,10)
    for i in range(1, n+1):
        print('*'*i)
print_random_triangle()