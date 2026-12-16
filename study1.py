'''print("hello world")
    #打印九九乘法表
for i in range(1,10):
    for j in range(1,i+1):
        print(j,"*",i,"=",i*j,end="\t")
    print()
    #给我设计一个ATM程序，1是查询余额，2是取款，3是存款，4是退出    
while True:
    print("1.查询余额")
    print("2.取款")
    print("3.存款")
    print("4.退出")
    choice = input("请输入你的选择：")
    if choice == "1":
        print("你的余额是10000元")
    elif choice == "2":
        money = int(input("请输入你要取的金额："))
        if money > 10000:
            print("余额不足")
        else:
            print("取款成功")
    elif choice == "3":
        money = int(input("请输入你要存的金额："))
        print("存款成功")
    elif choice == "4":
        print("退出成功")
        break
    else:
        print("输入错误，请重新输入")
import random 
print(random.random())
print(random.randint(1,10))
print(random.randrange(1,10,2))
print(random.choice([1,2,3,4,5,6,7,8,9,10]))
print(random.sample([1,2,3,4,5,6,7,8,9,10],3))
my_list = [1,2,3,4,5,6,7,8,9,10]
random.shuffle(my_list)
print(my_list)
#定义一个函数，随机生成六位数的验证码，要求均为数字
def get_code():
    code = ""
    for i in range(6):
        code += str(random.randint(0,9))
    return code
print(get_code())
#第三方jieba
import jieba
text = "我爱北京天安门"
print(jieba.lcut(text))'''
import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 1. 准备文本数据
text = """
人工智能是引领新一轮科技革命和产业变革的战略性技术。
人工智能具有溢出带动性很强的“头雁”效应。
在人工智能、量子信息、生物技术等前沿技术领域，
中国正在加快创新步伐。人工智能技术正在深刻改变人类的生产生活方式，
推动社会生产力整体跃升。数字经济、智能制造、智慧城市、智慧医疗等
新业态新模式蓬勃发展。人工智能的快速发展也带来了数据安全、隐私保护、
算法偏见等伦理治理挑战。我们需要在推动技术创新的同时，
建立健全人工智能治理体系，确保人工智能技术向善发展。
"""

# 2. 使用 jieba 进行中文分词
# cut_all=False 表示采用精确模式（默认），适合文本分析
words = jieba.lcut(text, cut_all=False)

# 3. 简单的数据清洗：过滤掉单字和不需要的停用词
# （在实际项目中，通常会加载一个停用词表文件 stop_words.txt）
stop_words = {'的', '是', '在', '等', '也', '我们', '需要', '具有', '带来'}
filtered_words = [word for word in words if len(word) > 1 and word not in stop_words]

# 将过滤后的词列表拼接成空格分隔的字符串（WordCloud 要求的格式）
text_processed = " ".join(filtered_words)

# 4. 配置并生成词云
# 注意：生成中文词云必须指定中文字体路径，否则会显示为方块
# Windows 系统通常可以用 "C:/Windows/Fonts/simhei.ttf" (黑体) 或 "msyh.ttc" (微软雅黑)
# Mac 系统通常可以用 "/System/Library/Fonts/PingFang.ttc" (苹方)
font_path = "C:/Windows/Fonts/simhei.ttf"  # 请根据你的操作系统修改此路径

wordcloud = WordCloud(
    font_path=font_path,          # 指定中文字体文件路径
    width=800,                    # 画布宽度
    height=600,                   # 画布高度
    background_color="white",     # 背景颜色，设为白色
    max_words=100,                # 最多显示的词数
    max_font_size=100,            # 最大字号
    collocations=False            # 避免重复计算双词词频
).generate(text_processed)        # 根据处理后的文本生成词云

# 5. 显示词云图
plt.figure(figsize=(10, 8), dpi=100) # 设置显示窗口大小
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")  # 关闭坐标轴显示
plt.show()

# 6. 将词云保存为图片文件
wordcloud.to_file("my_wordcloud.png")
print("词云已保存为 my_wordcloud.png")
