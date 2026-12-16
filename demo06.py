'''name = "zhangsan"  #可替换为你自己的姓名
student_id = "2025123456"  #可替换为你自己的学号
major = "DataScience"
phone = "13812345678"  #可替换为你自己的电话号码

# 要求完成以下操作：
# 使用索引获取姓名的第一个字符和最后一个字符；
# 使用切片获取学号中的入学年份；
# 获取学号后四位；
# 获取专业名称前四个字符；
# 对手机号进行简单隐藏，只显示前三位和后四位；

name = "zhangsan"  #可替换为你自己的姓名
student_id = "2025123456"  #可替换为你自己的学号
major = "DataScience"
phone = "13812345678"  #可替换为你自己的电话号码

first_char = name[0]
last_char = name[-1]
print("姓名第一个字符：", first_char)
print("姓名最后一个字符：", last_char)

year = student_id[0:4]
print("入学年份：", year)

id_last4 = student_id[-4:]
print("学号后四位：", id_last4)

major_front4 = major[:4]
print("专业前四个字符：", major_front4)

hide_phone = phone[:3] + "****" + phone[-4:]
print("隐藏后的手机号：", hide_phone)

str1="abc"
str2="def"
new_str=str1+str2
print(new_str)
str3=str1*10
print(str3)
str4="你"
str5="好"
print(ord(str4))
print(ord(str5))
print(str4>str5)
print(str4<str5)

list1 = [1,2,3,"abc",(1,2)]
print(len(list1))
print(len(str1))
print(len(str2))
print(len(str3))
print(len(str4))
print(len(str5))
'''
str1="my NAme"
new_str=str1.upper()#全大写
print(new_str)
print(str1)
print(str1.lower())#全小写
print(str1.capitalize())#首字母大写，其余小写
print(str1.title())#字符串中的每一个单词首字母都大写，其余小写

#find
words="NAme"
print(str1.find(words))
print(str1.rfind(words,6))#从第六位开始找
print(str1.rfind(words,2,6))#从第2位开始找到第六位

#replace()用于代替字符串中的字符
str2="my name is xxx beautiful girl"
print(str2.replace("is","IS"))
print(str2.replace("is","IS",-1))
print(str2.replace("is","IS",1))

#split()分割.
print(str2.split())
print(str2.split(','))
print(str2.split(':'))
print(str2.split(',',-1))
print(str2.split(',',2))

str1="asdfg"
str2="+-"
print(str2.join(str1))
print(str1.join(str2))





