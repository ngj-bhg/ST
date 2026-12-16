'''a=1
print(hash(a))
b=1.5
print(hash(b))
c="abcdefg"
print(hash(c))
tuple1=(1,3)
print(hash(tuple1))
lists1=[1,2,"hfenrg"]
str1="dgrhebbn"
list2=list[str](str1)
scores=[80,90,95,87]
for i in range(len(scores)):
    print(scores[i])
for score in scores:
    print(score)
list1=[1,2,"bhb",(1,2),["a","b","c"]]
print(list1[3])
print(list1[-2])
print(list1[2:4])
print(list1[-3:-1])

list1[2]="abcd"
print(list1)
list1[2:4]=["a","b"]
print(list1)
list1[2:4]=["a","b","c"]
print(list1)
list1[2:4]=["a"]
print(list1)
list_new=[7,9,0]
list1+=list_new
print(list1)
score=[120,100,25,60,90,91]
max_score=score[0]
min_score=score[0]
for score in score[0:6]:
    if score>max_score:
        max_score=score
    if score<min_score:
        min_score=score
print(min_score)
print(max_score)
#maxscore=max(score)
#print(maxscore)
#minscore=min(score)
#print(minscore)
#avgscore=sum(score)/len(score)
#print(avgscore)
nums=[0,5,10,33,8,19,25,6]
nums.append(2)
print(nums)
nums.insert(2,22)
print(nums)
nums.remove(33)
print(nums)
nums.reverse()
print(nums)
nums.sort()
print(nums)
nums.clear()
print(nums)
lst=[20,15,95,2,7,6]
lst.remove(20)
print(lst)
lst.reverse()
print(lst)
list1=[1,2,3,4,5,6,7,8,9]
mew_list1=[]
for new_list in list1:
    mew_list1.append(new_list*new_list)
print(mew_list1)
new_list2=[new_list*new_list*new_list for new_list in list1]
print(new_list2)
for list_ox in list1:
    if list_ox % 2==0:
        print(list_ox,"偶数")
new_list3=[list_ox for list_ox in list1 if list_ox %2==0]
print(new_list3)

list1=[1,2,3,4,5,6,7,8,9]
new_list_1=[list1 if list1%2!=0 else list1*list1 for list1 in list1]
print(new_list_1)
list1=[1,2,3,4]
list2=[5,6,7,8]
list3=[i+j for i in list1 for j in list2]
print(list3)
list1=[1,2,3,4]
list2=[5,6,7,8]
list3=[]
for i in range(len(list1)):
    sum=list1[i]+list2[i]
    list3.append(sum)
print(list3)

list3=[list1[i]+list2[i] for i in range(len(list1))]
print(list3)
a=(1)
print(type(a))
b=(1,)
print(type(b))
c=1,2,3
print(type(c))
a,b,c=1,2,3
print(type(c))
waste_list=[]
for i in range(4):
    gabby=input("输入分类垃圾")
    waste_list.append(gabby)
recyclable=("废纸","塑料瓶","塑料桶","易拉罐","金属元件","玻璃瓶","废旧衣物")
kitchen_waste=("剩菜","剩饭","过期食品","骨头","瓜果皮核","蛋壳")
harm=("废电池","废灯管","过期药品")
pther=("砖瓦灰土","餐巾纸","保鲜膜")
for waste in waste_list:
    if waste in recyclanle:
        print(f'{waste}是可回收')
    elif waste in kitchen_waste:
        print(f'{kitchen_waste}是厨余垃圾')
    elif waste in harm:
        print(f'{waste}是有害垃圾')
    elif waste in pther:
        print(f'{waste}是其他垃圾')
    else:
        print("为查询到")
dic={'name':'小明','age':'23','class':'py'}
result_one=dic.keys()
result_two=dic.values()
print(result_one)
print(result_two)
result_three=dic.items()
for key,value in result_three:
    print(key,value)

text="Python is useful and Python is easy"
text_lower=text.lower()
words=text_lower.split()
count_dict={}
for word in words:
    count_dict[word]=count_dict.get(word,0)+1
print(count_dict)
# 输入成绩列表
scores = [86, 92, 58, 75, 91, 66, 48, 100, 79, 83]

# 1.人数
count = len(scores)
# 2.平均分
avg = sum(scores) / count
# 3.最高分
high = max(scores)
# 4.最低分
low = min(scores)

# 5.统计及格人数（>=60）
pass_num = 0
for s in scores:
    if s >= 60:
        pass_num += 1

# 6.降序排列
desc_scores = sorted(scores, reverse=True)

# 输出结果
print("学生总人数：", count)
print("平均分：", avg)
print("最高分：", high)
print("最低分：", low)
print("及格人数：", pass_num)
print("成绩降序列表：", desc_scores)'''
person_info=[]
print("1.添加联系人")
print("2.查看通讯录")
print("3.删除联系人")
print("4.修改联系人")
print("5.查找联系人")
print("6.退出")
while True:
    fun_num=input("请输入你要使用的功能序号")
    if fun_num=="1":
        per_name=input("输入联系人姓名")
        phone_num=input("输入联系人电话号码")
        per_email = input('请输入联系人电子邮箱: ')
        per_address = input('请输入联系人的联系地址: ')
        if per_name.strip()== "":
            print("联系人姓名不能为空")
            continue
        else:
            per_dict={}
            per_dict.update(姓名=per_name,电话号码=phone_num,电子邮箱=per_email,联系地址=per_address)
            person_info.append(per_dict)
            print("保存成功")
    elif fun_num=="2":
        if len(person_info)==0:
            print("无联系人")
        for i in person_info:
            for title,info in i.items():
                print(title+':'+info)
    elif fun_num=="3":
        if len(person_info) == 0:
            print("通讯录为空，无法删除！\n")
            continue
        del_name = input('请输入要删除的联系人姓名: ')
        found = False
        for person in person_info:
            if person['姓名'] == del_name:
                person_info.remove(person)
                print(f"联系人 {del_name} 已成功删除！\n")
                found = True
                break
        if not found:
            print(f"通讯录中没有找到 {del_name}。\n")
    elif fun_num=="4":
        if len(person_info) == 0:
            print("通讯录为空，无法修改！\n")
            continue

        mod_name = input('请输入要修改的联系人姓名: ')
        found = False
        for person in person_info:
            if person['姓名'] == mod_name:
                print(f"找到联系人 {mod_name}。")
                person['手机号'] = input(f"请输入新的手机号 (当前为 {person['手机号']}): ")
                person['电子邮箱'] = input(f"请输入新的电子邮箱 (当前为 {person['电子邮箱']}): ")
                person['联系地址'] = input(f"请输入新的联系地址 (当前为 {person['联系地址']}): ")
                print(f"联系人 {mod_name} 信息修改成功！\n")
                found = True
                break
        if not found:
            print(f"通讯录中没有找到 {mod_name}。\n")
    elif fun_num=="5":
        if len(person_info)!=0:
            query_name=input("输入查找的联系人姓名")
            for i in person_info:
                if query_name in i.values():
                    index_num=person_info.index(i)
                    for title,info in person_info[index_num].items():
                        print(title+':'+info)
                else:
                    print("未查询到")
    elif fun_num=="6":
        print("退出成功")
        break






















