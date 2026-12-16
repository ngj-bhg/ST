'''char="A"
Ascii_1=ord(char)
print(Ascii_1)
char_1="a"
Ascii_2=ord(char_1)
print(Ascii_2)
char_2="0"
Ascii_3=ord(char_2)
print(Ascii_3)
print(f"U+{ascii_1:04X}")
print(f"U+{ascii_2:04X}")
print(f"U+{ascii_3:04X}")

print(f"U+{ascii_1:$>6X}")
print(f"U+{ascii_1:$<6X}")
print(f"U+{ascii_1:16X}")

str1="Let's go!"
str2='他说："你们好"'
str1='Let\'s go!'
str3="abc\rsdfghj"
print(str3)
str1="hurhgjernutbn"#切片只能从左往右
print(str1[0:9])
print(str1[-1:-3:-1])
print(str1[-1:-7:-2])
print(str1[:3])
print(str1[-5:])
print(str1[0:9:3])
str2=str1[:5:2]
print(str2)
str3=str1[2::2]
print(str3)
str4=str1[::2]
print(str4)'''
print("我叫%s,今年%d岁了"%("农贵江",19))#格式符%，用%d,%s,%c
print("我叫{},今年{}岁了".format("农贵江",19))#format()方法，模板字符串。format（值1，值2，值3），用{}站位
print("我叫{1},今年{0}岁了".format(20,"农贵江"))#当{}有数字时，表示对应format中的第几个数
#{内加入控制信息的语法格式如下[<值序号>:<格式控制标记>}<格式控制有标记>有六种:填充、对齐、宽度、，精度
words = "design"
print("{:10}".format(words))
print("{:>10}".format(words))
print("{:010}".format(words))
#，
num=5421531
num2=1886545486
print("{:,}".format(num))
print("{1:,}".format(num,num2))

#.精度
pi=3.1415926
print("{:.4f}".format(pi))

#f-string  格式f"{变量名}"
name="zhangsan"
age=20
print(f"我叫{name},今年{age}岁了")
print("我叫%s,今年%d岁了,身高%c"%("农贵江",19,172))
print("我叫{},今年{}岁了,身高{}".format("农贵江",19,172))
print("我叫{1},今年{0}岁了,身高{2}".format(20,"农",171))


