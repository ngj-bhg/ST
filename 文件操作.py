#打开（这个文件不存在）
#操作（读写操作，包含查看和写入）
#关闭（这个文件不存在）
#文件打开的方式有两种，第一种，open（），with open（）
#f = open(路径，模式，编码)
#f=open("text.txt")
#r/rb:只读模式  字节流，rb是二进制模式
#w/wb：只写模式，不存在则创建，存在则覆盖
#a/ab：追加模式，不存在则创建，存在则追加
#r+/rb+：读写模式read+write

#文件打开
#f=open("text.txt","r",encoding="utf-8")
#读取文件内容，1.全部读，read（）2.只读一行，readline（）3.只读几行，readlines（）
#print(f.read())
#print(f.readline())
#print(f.readlines())


#文件关闭
#f.close()

#如果读取一个不存在的文件，会怎么样
#f = open("text1.txt","r",encoding="utf-8")
#print(f.read())

#自己写
f = open("text1.txt","w",encoding="utf-8")
#print(f.write("hello"))
#print(f.write("world"))
#a
file=open("text1.txt","a",encoding="utf-8")
location=file.write("hello world")
print(location)
file.read(5)
locaation = file.tell()
print(locaation)
file.close()
file = open("text1.txt","r",encoding="utf-8")
file.seek(6,0)
result = file.read(5)
print(result)
file.close()


