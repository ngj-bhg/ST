#类包含两大类，一种叫做属性，一般是名词，比如颜色，尺寸
#另一种是方法，一般是动词，函数，比如画一个圆，画一个矩形
#属性name，age，sex，height，weight,is_married
#函数：def方法
#python中使用关键字classq
#class 类名:
    #属性=属性值
    #def 方法名(self):
        #pass #一般用来描述这个方法做什么
#（大驼峰命名法）class person:
# class  My_Age:
# 类的实例化：创建对象
#格式 对象名=类名（）
# 
# 访问属性或者是调用方法一般格式如下：
# 对象名.属性名
# 对象名.方法名（）
'''class person:#定义了人类
    name="张三"
    height="175cm"
    age=18
    #以上就是定义了人的属性
    def eat(self):
        print("吃")
    def sleep(self):
        print("睡")
#实例化
lj = person()
#访问属性
print(lj.name)
#访问方法        
lj.eat #通过对象访问属性

#类属性是类和对象共同的属性，它可以被访问，也可以被类实例化的所以对象访问
xhs = person()
xhs.drink()

#如果采用类访问属性，格式如下：类名.属性名
print(Person.name)  # 小主

#类属性可以通过类或者对象访问，但是只能通过类进行修改
lj = Person("小刘")  # 这个虽然将name改成了小刘。但是并不是修改类属性中的name
print(lj.name)  # 小刘
print(Person.name)  # 小主

#通过类修改类属性，将其改为小李
Person.name = "小李"
print(Person.name)  # 小李
print(lj.name)  # 

#访问实例对象，注意，实例是跟对象有关
#可以通过self.属性名 = 属性值
#实例属性通常定义在类的构造方法中

#需求，如何访问Person中的实例属性值
lj.eat() #打开这个大门
print(lj.weiht)

# print(Person.weight)
lj.weiht = "70kg"
print(lj.weiht)

#可以动态添加实例属性,如果在类的外面增加一个实例属性，哪个对象增加的，意味着只能那个对象访问
lj.sex = "男"
print(lj.sex)
xhs.eat()
print(xhs.weiht)
print(xhs.sex)


#需求 定义一个狗类型，属性：颜色，年龄，性别，体重，方法：吃，睡，叫，创建一个对象，根据对象增加特有属性，并且调用狗类的部分属性和方法，然后修改属性值
# 定义狗类
# 定义狗类
class Dog:
    def __init__(self, color, age, gender):
        self.color = color
        self.age = age
        self.gender = gender

    def eat(self):
        print(f"{self.color}的小狗正在吃东西")

    def drink(self):
        print(f"{self.color}的小狗正在喝水")

    def play(self):
        print(f"{self.color}的小狗正在玩耍")


# 创建对象
dog1 = Dog("黄色", 2, "公")
# 给对象增加特有属性（实例独有，不属于类）
dog1.name = "旺财"

# 调用方法
dog1.eat()
dog1.drink()
dog1.play()

# 打印所有信息
print(f"小狗名字：{dog1.name}，颜色：{dog1.color}，年龄：{dog1.age}，性别：{dog1.gender}")

# 实例化
bomei = Dog()  # 创建了一个对象，对象叫做bomei

# print(bomei.__salary)
# print(Dog.__salary)

bomei.eat()

# 访问属性
print(bomei.color)
bomei.eat()

# 创建对象的自己的属性，这种就叫实例属性
# bomei.color = "白色"  # 对象的属性
# Dog.color = "灰色"    # 类的属性
bomei.name = "博美"

taidi = Dog()

# print(taidi.color)

#方法.按照定义可以分为实例方法，类方法和静态方法
class Car: 
    def test(self):
        print("我是实例方法")
    def test2(self):
        self.test()    
car = Car()
car.test2()

class Car:
    wheels = 4
    @classmethod
    def my_test(cls):
        print("我是类方法")
    @staticmethod
    def test():
        print(Car.wheels)
        Car.my_test()
    car = Car()
    car.test()
#实例方法，定义在类内部，第一个参数必须是self，表示该方法所属的对象，实例方法可以访问类属性和实例属性，实例方法智能通过对象调用
#类方法是定义在类内部，第一个参数必须cls，要用一个装饰器@classmethod来修饰。既可以通过类也可以通过对象调用
Dog.play()
bomei.play()
#静态方法，定义在类内部，采用装饰器@staticmethod修饰，可以不用任何参数，既可以通过类也可以通过对象调用
print("################")
Dog.sleep()
bomei.sleep()
print("################")
#构造方法  ******，以下单奶茶为例，下单柠檬水、下单了奶茶喊------》商家，出一个小票：用户昵称：、下单时间，下单种类，备注
#__init__()方法，在创建对象的时候，对对象进行初始化操作。

#构造方法按照参数的有无，分为有参构造，无参构造

class Order:
    #构造一个无参的构造方法，这个方法给他初始值，很不推荐使用
    # def __init__(self):
    #     self.name = "小王"
    #     self.time = "2022-10-10"
    #构造一个有参的构造方法
    def __init__(self,name,time,kind,words):
        self.name = name
        self.time = time
        self.kind = kind
        self.words = words
    def show(self):
        print("你的昵称是:",self.name)
        print("下单时间是:",self.time)
        print("下单种类是:",self.kind)
        print("备注是:",self.words)

#实例化对象
user = Order("张三","2022-10-10","柠檬水","去冰")
user.show()'''
#设计一个 Circle（圆）类，该类中包括属性 radius（半径），还包括 **init**()、get_perimeter ()（求周长）和 get_area ()（求面积）共 3 个方法。设计完成后，创建 Circle 类的对象求圆的周长和面积。
# 导入圆周率
import math

# 定义圆类Circle
class Circle:
    # 构造方法，初始化半径
    def __init__(self, radius):
        self.radius = radius  # 半径属性

    # 求周长方法
    def get_perimeter(self):
        # 圆周长公式：2 * π * r
        return 2 * math.pi * self.radius

    # 求面积方法
    def get_area(self):
        # 圆面积公式：π * r²
        return math.pi * self.radius ** 2


# 创建Circle对象，半径设为5
c1 = Circle(5)
# 调用方法输出周长、面积
print("圆的周长：", c1.get_perimeter())
print("圆的面积：", c1.get_area())
#s设计一个Coures(课程)类，该类中包含number（编号），name（名称），teacher（任课老师），location（上课地点）共4个属性，其中location是私有属性，还包括__init__(),show_info()共2个方法。设计完成后，创建Coures类的对象，并输出课程信息。
# 定义课程类Course
class Course:
    # 构造方法，初始化全部属性
    def __init__(self, number, name, teacher, location):
        self.number = number      # 课程编号
        self.name = name          # 课程名称
        self.teacher = teacher    # 任课老师
        self.__location = location # 上课地点，私有属性（双下划线开头）

    # 显示课程信息的方法
    def show_info(self):
        print(f"课程编号：{self.number}")
        print(f"课程名称：{self.name}")
        print(f"任课教师：{self.teacher}")
        print(f"上课地点：{self.__location}")


# 创建课程对象
cou1 = Course("C001", "Python程序设计", "李老师", "3号教学楼205教室")
# 调用方法打印信息
cou1.show_info()
