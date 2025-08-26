import calendar;

print('Hello, World!')
# 初识 python
# 这是一个简单的 Python 程序，用于计算列表中数字的总和和平均值。
# 通过定义两个函数来实现：sum 和 sum2

def sum (numbers):
    if len(numbers) == 0 or numbers is None:
        return 0
    total = 0
    for number in numbers:
        total += number
    return total



def sum2(numbers):
     if len(numbers) == 0 or numbers is None:
        return 0
     total = sum(numbers)
     length = len(numbers)
     return total / length if length > 0 else 0


numbers = [1, 2, 3, 4, 5]
# result = sum(numbers)
# result2 = sum2(numbers)
# print("sum", result)
# print("average", result2)

# 数据类型

# 内置type函数

print(type(1))  # <class 'int'>
print(type(1.0))  # <class 'float'>
print(type("Hello"))  # <class 'str'>
print(type([1, 2, 3]))  # <class 'list'>
print(type((1, 2, 3)))  # <class 'tuple'>
print(type({1, 2, 3}))  # <class 'set'>
print(type({"key": "value"}))  # <class 'dict'>
# 其他类型
print(type(None))  # <class 'NoneType'>
print(type(True))  # <class 'bool'>
# 其他类型
print(type(b"Hello"))  # <class 'bytes'>

# id 函数  power函数



# 字符串的切片

tempStr = "wangkehui"

print(tempStr[0:3])  # wang
print(tempStr[3:])  # kehui
print(tempStr[:3])  # wang
print(tempStr[-3:])  # hui

# 字符串的循环

for item in tempStr:
    print(item)

# 分支结构

name1 = '张三'

def logFunc ():
    if name1 =='张三':
        print("我是张三本人")
    else:
        print("我是其他人")


logFunc()


# and  or  not


def logFunc2 ():
    if name1 != None and name1 == '张三':
        print('我是有名字的 我叫张三')
        
def logFunc3 (number):
    if number == 1 or number == 5:
        print("这是一个数字>>",number)
        return
    if number == 6:
        print("真是6嗷")
        return
    print("其他数字")

def logFunc4():
    a = True
    print(not a)
    print(not not a)
    
        
logFunc2()
logFunc3(3)
logFunc4()

#三目运算符
# <true条件> if <条件> else <false条件>


# 写一个函数判断闰年 
def isLeapYear (year):
    isBol = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print("isBol>>",isBol)
    print("这是一个闰年") if isBol else print("这不是一个闰年")
    return isBol


# 也可以通过内置的calendar函数进行计算

isLeapYear(2024)

print(calendar.isleap(2024))



# if-elif-else

def logFunc5(name):
    if name == 'zhangsan':
        print("我是张三")
    elif name == 'lisi':
        print("我是李四")
    elif name == 'wangwu':
        print("我是王五")
    else:
        print("我是其他人")
logFunc5('zhangsan')

# 也可以使用match-case语句（Python 3.10及以上版本）
# def logFunc6(name):
#     match name:
#         case 'zhangsan':
#             print("我是张三")
#         case 'lisi':
#             print("我是李四")
#         case 'wangwu':
#             print("我是王五")
#         case _:
#             print("我是其他人")
# logFunc6('lisi')








    
