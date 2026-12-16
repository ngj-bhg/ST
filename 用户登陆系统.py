#登陆平台，账号，密码，注册，登陆

#密码本，存放账号密码，用字典存储
#info ={}

#定义函数
#定义登陆函数
#def login():  #登陆  判断账号不存在 （对应密码本中的“关键字”），密码对不对
# 初始化账号数据（模拟数据库）
info = {}

# 加载文件里的账号
def load_user():
    global info
    try:
        f = open("user.txt","r",encoding="utf-8")
        lines = f.readlines()
        f.close()
        for line in lines:
            line = line.strip()
            if line:
                u,p = line.split(":")
                info[u] = p
    except:
        # 文件不存在就跳过
        pass

# 保存账号到文件
def save_user():
    f = open("user.txt","w",encoding="utf-8")
    for u,p in info.items():
        f.write(f"{u}:{p}\n")
    f.close()

def denglu():
    while True:
        username = input("请输入用户名：")
        pwd = input("请输入密码：")
        if username not in info:
            print("用户不存在,请先注册")
            register()
        else:
            if pwd == info[username]:
                print("登录成功")
                break
            else:
                print("密码错误，请重新输入密码！")

def register():
    while True:
        user = input("请输入要注册的用户名：")
        if user in info:
            print("该用户名已经被注册，请换一个！")
            continue
        pwd1 = input("请输入你的密码：")
        pwd2 = input("请再次输入密码确认：")
        if pwd1 == pwd2:
            info[user] = pwd1
            save_user()
            print("注册成功，即将跳转登录！")
            denglu()
            break
        else:
            print("两次输入密码不一致，请重新注册！")

def main():
    load_user()
    while True:
        flag = input("你是否有账号（Y/N）：")
        if flag == "Y" or flag == "y":
            denglu()
            break
        elif flag == "N" or flag == "n":
            register()
            break
        else:
            print("输入错误，请重新输入！")

if __name__ == "__main__":
    main()




