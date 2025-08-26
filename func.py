from functools import reduce

# 函数 直说几个重要的东西

# lambda函数
def add(x,y):
    return x+y

# lambda

add2 = lambda x,y:x+y

print(add(1,3))
print(add2(3,4))


# 配合map,sorted,filter函数使用

# map 映射函数  跟JS中的map效果是一样的  对可迭代对象中的每一个元素应用一个函数  相当于把元素作为参数传递到函数中
# 对元素中的每一项开平方
listArr = list(map(lambda x:x*x,list(range(5))))
print("listArr>>",listArr)

# 整理一下这个list 加上key为每一项的index

userList = [{"name":"张三","age":10},{"name":"张三2","age":101}]
indexUserList = enumerate(userList)
resUserList = map(lambda item : {**item[1],"key":item[0]},indexUserList)
print("resUserList>>",list(resUserList))





# sorted  排序用的 iterable: 可迭代对象（如列表、元组、字符串等） key: 一个函数，指定排序依据（如 key=len、key=lambda x: x[1]）reverse: 是否反向排序（默认是 False）
print(sorted([1,4,2,3,1]))

print(sorted(['banana', 'apple', 'pear'],key=len))

data = [('Tom', 90), ('Lucy', 85), ('Jack', 95)]

# resSort = sorted(data,key=lambda x:x[1],reverse=True)
resSort = sorted(data,key=lambda x:x[1],reverse=False)

print(resSort)



# filter 函数function: 判断条件的函数，返回 True/False  iterable: 可迭代对象

tempArrList:list=[1,1,2,3,4,5,6]

resFilter = filter(lambda item:item !=1,tempArrList)

print("resFilter>>",list(resFilter))


# 数组去重

tempArrList2 = [1,1,2,2,3,4]
def findArrItemAndIndex(arr:list, targetValue):
    """查找数组中是否存在目标值，存在则返回元素和索引，不存在返回None"""
    res = None
    for index, element in enumerate(arr): 
        if element == targetValue:
            res = {
                "target": element,
                "index": index
            }
            break 
    return res
        
  
            
def arrUnique(arr:list):
    """数组去重函数"""
    resArr = []
    for item in arr:
        # 使用findArrItemAndIndex检查元素是否已存在
        target = findArrItemAndIndex(resArr, item)
        if target is None:  # 如果没找到(target为None)，则添加到结果数组
            resArr.append(item)
    return resArr

    
    
# 直接用not in

def arrUnique2(arr:list):
    resArr = []
    for item in arr:
        if item not in resArr:  
            resArr.append(item)
    return resArr
    
# 执行并打印结果
print("去重结果:", arrUnique2(tempArrList2))








# reduce 函数   需要引入  from functools import reduce

# reduce(function, [x1, x2, x3],initValue)  ==== function(function(function(initValue, x1), x2), x3)
# 如果没有initValue的话会第一次 会默认去 x1和x2
# 然后将 function(x1,x2)的值作为x  x2作为y  进行下一轮次的循环
# 以此类推

def sumReduce (listArr):
    result = reduce(lambda x,y:x+y,listArr)
    print("resultSum🚀~~~>>",result)

sumReduce([1,2,3,4])


# 字符串拼接

def addAtr (*arg):
    resultStr = reduce(lambda x,y:x+y+' ',arg,"I ")
    print("resultStr>>",resultStr)
    
addAtr("love","you","very","match")











# 异常捕获  捕获异常 try...expect...else...finally...   抛出异常  raise
# 常见的内建异常类型
# ValueError  值不合法
# TypeError   类型不匹配
# KeyError  字典中找不到键
# IndexError 索引越界
# ZeroDivisionError  除以0报错
# FileNotFoundError   文件未找到
# Exception 	所有异常的基类



#一个函数抛出异常并捕获

def findUserByName(name):
    userList=[{"name": "张三"}, {"name": "李四"}]
    target = next((user for user in userList if user['name'] == name),None)
    print("找到用户了>>",target)
    if not target:
        raise Exception(f'找不到用户{name}')
    
try:
    findUserByName('李四')
except Exception as error:
    print("error>",error)
    
    
    
    
    

    
    
# *args 和  **kwargs
# *args 把多余的位置参数打包成一个 tuple
# **kwargs 把多余的关键字参数打包成一个 dict


def test(name,*args,**kwargs):
    print("name>>",name)
    print("args>>",args)  #(111, 222, 333, 444, {'name': 'zhagnsan'})
    print("kwargs>>",kwargs) #{'key': '1', 'name2': '张三'}
    
test("张三",111,222,333,444,{"name":"zhagnsan"},key="1",name2="张三")
    

def test2(**kwargs):
    print("kwargs2>>",kwargs) #{'key': '1', 'name2': '张三'}
    
test2(key="1",name="张三")

# 高阶函数

def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}，参数:", args, kwargs)
        return func(*args, **kwargs)
    return wrapper
    
# *args 和  **kwargs  还可以用来拆包使用
# 举个例子
numsList=[1,2,3,4]
print("🚀~~",[*numsList,6,7])
dictObj = {
    "name":"zhangsan",
    "age":10
}

print("🚀~~~",{**dictObj,"sex":"男性"})
    
    
    
    
    
    
    
    
    
# 生成器和迭代器

# 迭代器 迭代器是实现了 __iter__() 和 __next__() 方法的对象，表示一个可以逐个返回其元素的对象。
#iter(obj) 用于获取对象的迭代器；

#next(it) 逐个返回值，直到结束时抛出 StopIteration。

nums = [1, 2, 3]
# 获取对象的迭代器
gen = iter(nums)
# print(gen)
# print(next(gen))
# print(next(gen))
# print(next(gen))


# 生成器
#生成器是一种特殊的迭代器，它用函数的方式定义，内部使用 yield 来逐个生成值，按需执行，不会一次性将所有值加载到内存中

# 一个简单的生成器

def count_up_to(n):
    num = 0
    while num < n:
        yield num
        num +=1

gen2 = count_up_to(5)

# print(next(gen2))

# 生成器表达式

gen3 = (num**2 for num in range(1,4))  # 这只是一个生成器  他每次调用一次next才会进行一次循环 然后把值给num**2返回出去  它不会像列表推导式一样[x**2 for x in range(3)]  一样一下子生成到内存中，他只会在next的时候才会进行取值

print(next(gen3))  # 1
print(next(gen3))  # 4
print(next(gen3))  # 9

print(">>>",[x**2 for x in range(3)])
# 生成器表达式 + if   就想我们刚才写的找人的例子
userList2=[{"name": "张三"}, {"name": "李四"}]
name2 = '张三'
target = next((user for user in userList2 if user['name'] == name2),None)

# 这段函数 会一次一次的执行,直到满足条件后把值给返回，找不到了就返回None
# next((user for user in userList2 if user['name'] == name2),None)
# 上边这段表达式中 user就是next要返回的值


# 例子 我们来实现一个分页器的操作
itemList = [
    {"name": "笔记本电脑", "price": 5999, "id": 1},
    {"name": "智能手机", "price": 3999, "id": 2},
    {"name": "无线耳机", "price": 899, "id": 3},
    {"name": "机械键盘", "price": 499, "id": 4},
    {"name": "显示器", "price": 1299, "id": 5},
    {"name": "平板电脑", "price": 2599, "id": 6},
    {"name": "智能手表", "price": 1599, "id": 7},
    {"name": "游戏鼠标", "price": 299, "id": 8},
    {"name": "蓝牙音箱", "price": 399, "id": 9},
    {"name": "移动电源", "price": 199, "id": 10}
]

def getItemList(page,limit):
    # 第一页取的数据是从 0 往后取limit条
    # 第二页取的从 1*limit 再往后取limit条
    if page < 1 or limit <= 0:
        return []
    start =(page - 1) * limit
    end = start + limit
    if start >= len(itemList):
        return []
    
    return itemList[start:end]

print(getItemList(1,2))
print(getItemList(2,2))



def paginate(data, page_size):
    """
    模拟分页读取数据，每次返回 page_size 条
    """
    total = len(data)
    for i in range(0, total, page_size):
        yield data[i:i+page_size]


data = list(range(1, 21))  # 假设这是从数据库或接口拿到的用户数据

for page in paginate(data, 5):
    print("下一页：", page)
    
    
    
    
# 我们来实现一下
class Counter:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self  # 必须返回一个迭代器对象

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        else:
            val = self.current
            self.current -= 1
            return val
        
counterList = list(Counter(5))

# for num in counterList:
#     print(num)
print(counterList)






















