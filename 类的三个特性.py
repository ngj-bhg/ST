'''class Hero:
    def __init__(self, name, sex):
        self.name = name
        self.sex = sex
        self.__age=0
        def get_age(self,age):
            if age<0:
                print("年龄不能小于0")
            else:
                self.__age=age

def get_age(self):
    return self.__age

    def set_age(self,age):
        if age<0:
            print("年龄不能小于0")
        else:
            self.__age=age

    def get_age(self):
        return self.__age

lb = Hero("鲁班","男")
#print(lb.__age) 对象无法直接访问私有属性，但是可以利用设置和获取共有方法来获取
# lb.set_age(-10)
lb.set_age(10)
print(lb.get_age())

#假设一个成绩类，score,0-100,把score作为一个私有属性，然后利用封装的原理修改和调用这个score


# python中一般使用print()来输出调试

#封装：把属性和方法封装到类中，通过调用类的方法来访问和修改属性

# 但是你输入的参数中小于0或者大于100，那么就会返回一个提示。如果在0-100之间，那么你就正常访问
class Score:
    def __init__(self, score):
        self.__score = score

    #设置一个set_xxx方法，用来约束这个属性值
    def set_score(self, score):
        if score < 0 or score > 100:
            print("输入的参数不合法")
        else:
            self.__score = score
    def get_score(self):
        return self.__score
student = score(100)
print(student.get_score())

#以上就是当类中封装了私有属性时，可以利用setter和getter方法来设置和获取这个属性值
#修改你年龄
class Person:
    def __init__(self, name):
        self.name = name
        self.__age = 0

    def set_age(self, age):
        if age < 0 or age > 120:
            print("输入的参数不合法")
        else:
            self.__age = age  #类似于通过对象修改类中私有属性的值

    def get_age(self):
        return self.__age

person = Person("小王")
person.set_age(10)'''

class Hero:  #姓名，性别   self指的就是对象本身
    def __init__(self, name, sex):
        self.name = name
        self.sex = sex
        self.__age = 0  #定义类的时候不想让私有属性直接被对象访问

    def skill(self):
        print("技能")
#定义一个射手类，继承hero类
class Shooter(Hero):
    pass  #这个是一个占位符，如果你还没有想到写什么的时候用，

hy = Shooter("后羿", "男")
hy.skill()

#多继承
class Fashi:
    def skill(self):
        print("法师技能")
    def du(self):
        print("毒")
class Daye:
    def skill(self):
        print("打野技能")
    def kill(self):
        print("击杀")

class Hero1(Fashi, Daye):
    pass

smy = Hero1()
smy.du()
smy.kill()
smy.skill()  #会调用法师的skill方法

class Hero2(Daye, Fashi):  #多继承
    pass

daji = Hero2()
daji.skill()  #会调用daye的skill方法

#在多继承中，如果有多个父类且父类中有相同的方法，那么子类会调用第一个父类中的那个方法

#重写，如果子类里面与父类有相同的方法，调用的时候，只会调用自己的那个方法
daji.skill()

class Person:
    def say_hello(self):
        print("打招呼！")

class Chinese(Person):  # super() 代表调用父类中的方法或者属性
    def say_hello(self):
        print("吃了吗？")
        print("-" * 10)
        super().say_hello()

    