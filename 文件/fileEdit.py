import os
# os 库
# os.system()  执行一条系统命令
os.system('ls')

# 获取当前工作路径
# print(os.getcwd())


# 列出当前目录下所有文件
# print(os.listdir())


# 创建文件夹
# 创建单个文件夹
# os.mkdir('这是一个新建的文件夹')
# 创建深层dir
# os.makedirs('文件夹/新建文件夹')
# 删除文件夹 
# os.rmdir()
# 递归删除文件夹
# os.removedirs()


# 删除文件
# os.remove('./assets/first.txt')
# 重命名
#rename("old.txt", "new.txt")


# os.path

# 自动拼接路径

urltemp = os.path.join(os.getcwd(),'111')
print(urltemp) #/Users/wangkehui/Desktop/project/PY/文件/111

# 判断路径是否存在
print(os.path.exists(f"{os.getcwd()}/111"))   # False

# 判断是不是文件
print(os.path.isfile("./assets/isFiles.txt")) # True

# 判断是不是文件夹
print(os.path.isdir("./assets/isFiles.txt")) # True

# 获取文件后缀
print(os.path.splitext("./assets/isFiles.txt")[1]) #('./assets/isFiles', '.txt')

# 获取文件名字部分
print(os.path.basename("./assets/isFiles.txt")) #('isFiles.txt')

# 来做个小例子  获取example 下边所有的.txt文件

def getAllTxtFile ():
    result = []
    curPath = os.getcwd()
    targetPath = os.path.join(curPath,'example')
    if os.path.isdir(targetPath) is False:
        return []
    
    files = os.listdir(targetPath)
    if len(files) == 0:
        return []
    
    print(files)
    for fileItem in files:
        if(os.path.isfile(f"{targetPath}/{fileItem}") and os.path.splitext(f"{targetPath}/{fileItem}")[1] == '.txt'):
            result.append(fileItem)
    return result

result = getAllTxtFile()
# print("result>>",result)





# 打开一个文件 并读取
with open("./assets/first.txt") as tempF:
    dataStr = tempF.read() # 读取全部文件
    # print(dataStr)
    tempF.seek(0)  # 改变光标的位置
    # dataStr1 = tempF.readline() #一行一行的读
    # dataStr2 = tempF.readline() 
    dataStr3 = tempF.readlines()
    # print("dataStr>",dataStr1)
    # print("dataStr>",dataStr2)
    # print("dataStr>",dataStr3)
    
    
# open 函数第二个参数是控制打开模式的
# 'r'	只读模式（默认）

# 'w'	写入模式，覆盖原文件
# 'a'	追加写入
# 'r+'	读写模式，不清空	
# 'w+'	读写模式，清空原内容	
# 'a+'	读+追加模式	

# 这样运行就是把原来文件内容覆盖
# with open("./assets/second.txt",'w') as secondFunc:
#     secondFunc.write("新的内容") 



# with open("./assets/second.txt",'r+') as secondFunc:
#     originText = secondFunc.read()
#     secondFunc.write(f"{originText}\n新的内容2") 


# with open("./assets/second.txt",'a+') as secondFunc:
#     secondFunc.write(f"\n新的内容3") 

# writelines
with open("./assets/third.txt",'a+') as secondFunc:
    secondFunc.write('\n')
    secondFunc.writelines(["唐诗","宋词"]) 




# 创建一个文件
# open的时候如果文件不存在她会自动创建
with open("./assets/fourth.txt",'a+') as secondFunc:
    secondFunc.write('\n')
    secondFunc.writelines(["唐诗","宋词"]) 
    
    
# 例子日志记录
# log.py


# jieba 库  句子分割成词




# PIL 库



