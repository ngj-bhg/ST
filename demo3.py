'''
# 存储账号
admin_account = {"admin": "123456"}
user_account = {}

def main():
    while True:
        is_first = input("是否首次使用？(y/n):")
        if is_first == "y":
            print("正在初始化...")
        # 选择用户类型
        while True:
            print("\n1.管理员  2.普通用户")
            select = input("请选择用户类型：")
            if select == "1":
                # 管理员登录
                name = input("管理员账号：")
                pwd = input("管理员密码：")
                if name in admin_account and admin_account[name]==pwd:
                    print("管理员登录成功！")
                    return
                else:
                    print("管理员登录失败，重新选择类型")
            elif select == "2":
                #普通用户
                reg = input("是否注册？(y/n):")
                if reg == "y":
                    new_name = input("设置账号：")
                    new_pwd = input("设置密码：")
                    user_account[new_name] = new_pwd
                    print("注册完成！")
                #普通用户登录
                u_name = input("普通用户账号：")
                u_pwd = input("普通用户密码：")
                if u_name in user_account and user_account[u_name]==u_pwd:
                    print("普通用户登录成功！")
                    return
                else:
                    print("普通用户登录失败，重新选择类型")
            else:
                print("输入有误，请重新选择用户类型")

if __name__ == "__main__":
    main()'''
# 存储学生账号 {账号:密码}
student_users = {}
# 学生信息
student_data = {
    "张三": {
        "成绩": {"语文":85, "数学":92, "英语":78},
        "课程": ["高等数学","大学英语","计算机基础"],
        "休息时间": "12:00-14:30，18:00-22:30",
        "宿舍就寝": "23:00熄灯，6:30起床",
        "通知": ["本周三下午机房实训","下周一高数单元测试"]
    }
}

def register():
    print("=====学生注册=====")
    username = input("请设置账号：")
    if username in student_users:
        print("该账号已存在！注册失败")
        return False
    pwd = input("请设置密码：")
    student_users[username] = pwd
    # 新建学生空白信息
    student_data[username] = {
        "成绩": {},
        "课程": [],
        "休息时间": "自行安排",
        "宿舍就寝": "23:00熄灯",
        "通知": []
    }
    print("✅注册成功！可以登录")
    return True

def login():
    print("=====学生登录=====")
    username = input("账号：")
    pwd = input("密码：")
    if username in student_users and student_users[username]==pwd:
        print("✅登录成功！欢迎进入学生管理系统")
        return username
    else:
        print("❌账号或密码错误")
        return None

def show_menu():
    print("\n========功能菜单========")
    print("1. 查看成绩")
    print("2. 查看课程")
    print("3. 查看休息时间")
    print("4. 查看宿舍就寝情况")
    print("5. 查看通知")
    print("0. 退出系统")
    print("========================")

def main():
    while True:
        print("\n====学生管理系统====")
        print("1.登录  2.注册  0.退出")
        op = input("请选择：")
        if op == "0":
            print("系统退出")
            break
        elif op == "2":
            register()
        elif op == "1":
            stu_id = login()
            if stu_id is None:
                continue
            # 登录成功后进入功能循环
            while True:
                show_menu()
                choice = input("请选择功能：")
                info = student_data[stu_id]
                if choice == "1":
                    print("【成绩】", info["成绩"])
                elif choice == "2":
                    print("【课程】", info["课程"])
                elif choice == "3":
                    print("【休息时间】", info["休息时间"])
                elif choice == "4":
                    print("【宿舍就寝】", info["宿舍就寝"])
                elif choice == "5":
                    print("【通知】")
                    for msg in info["通知"]:
                        print("-",msg)
                elif choice == "0":
                    print("退出到登录界面")
                    break
                else:
                    print("输入无效，请重新选择")
        else:
            print("输入错误，请重新选择")

if __name__ == "__main__":
    main()


    