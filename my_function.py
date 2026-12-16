'''c=18#全局变量
def my_sum(a=1,b=2):
    sum1=a+b#局部变量
    global c
    c=12
    sum1=a+b+c
    return sum1
result=my_sum(2,3)
print(result)
print(c)
init_QAs = {
    "诗仙是谁": "李白",
    "中国第一个朝代": "夏朝",
    "三十六计的第一计是什么": "瞒天过海",
    "天府之国是中国的哪个地方": "四川",
    "中国第一长河": "长江"
}
print(init_QAs.keys())
print(init_QAs.values())
print(init_QAs.get("诗仙是谁"))
print(init_QAs.get("诗仙是谁",0))
init_QAs.update(name="dufu")
def train(question,answer):
    init_QAs[question]=answer
    print("训练完成")
train("我们的专业是什么？","大数据")
print(init_QAs.items())
def chat(question):
    if question in init_QAs.keys():
        print("小智：" + init_QAs[question])
    else:
        print("小智：我还没有接受过该训练！")

while True:
    print("欢迎使用小智，请选择你的操作：")
    print("t:训练")
    print("c:聊天")
    print("l:退出")
    choice=input("输入指令")
    if choice=="t":
        # pass
      qs=input("输入问题")
      awer=input("输入答案")
    elif choice=="c":
        #pass
        qs = input("输入问题")
        if len(init_QAs)==0:
            print("我还没有接受训练")
        else:
            chat(qs)
    elif choice=="l":
       # pass
        print("下次见")
    else:
        #pass
       print("请输入正确的指令")
def coup(x,y):
    if x>y:
        print("x是最大值")
    else:
        print("y是最大值")
mymax=lambda x,y:max(x,y)
print(mymax(1,2))
n=int(input("输入你需要的阶乘："))
i=1
fact=1#存储累积
while i<=n:
    fact=fact*i
    i=i+1
print(fact)
def jc(n):
    if n==1:
        return 1
    else:
        return n*jc(n-1)
def sum(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return sum(n-1)+sum(n-2)
print(sum(15))'''
def count_chars(s):
    digit = 0
    letter = 0
    space = 0
    other = 0
    for ch in s:
        if ch.isdigit():
            digit += 1
        elif ch.isalpha():
            letter += 1
        elif ch == ' ':
            space += 1
        else:
            other += 1
    return digit, letter, space, other


def hanoi(n, src, mid, dest):
    if n == 1:
        print(f"{src} -> {dest}")
        return
    hanoi(n - 1, src, dest, mid)
    print(f"{src} -> {dest}")
    hanoi(n - 1, mid, src, dest)


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def print_primes():
    result = []
    for n in range(2, 101):
        if is_prime(n):
            result.append(n)
    print("1~100以内的素数：")
    print(result)
    print(f"共 {len(result)} 个")


if __name__ == "__main__":
    print("=" * 40)
    print("第4题测试：")
    s = "Hello 123 World! @#$"
    d, l, sp, o = count_chars(s)
    print(f"测试字符串：{s}")
    print(f"数字：{d} 个，字母：{l} 个，空格：{sp} 个，其他：{o} 个")

    print("=" * 40)
    print("第5题测试（3个盘子，A移到C，借助B）：")
    hanoi(3, 'A', 'B', 'C')

    print("=" * 40)
    print("第6题测试：")
    print_primes()

