

# 遍历和循环结构
# for语句
# for 变量 in 数据:
#   循环体
# List 类型 索引是从0开始  倒过来是从-1开始  取值和切片都可以
def loopList(arr):
    for i in arr:
        print(i)

listArr = ['a', 'b', 'c', 'd']
#取值
print(listArr[0])
#切片
print(listArr[1:3])  # ['b', 'c']
print(listArr[2:])  # ['c', 'd']

# +操作和 *操作
print(listArr + ['e', 'f'])  # ['a', 'b', 'c', 'd', 'e', 'f']
print(listArr * 2)  # ['a', 'b', 'c', 'd', 'a', 'b', 'c', 'd']

loopList(listArr)


# exchange 交换
def exchange(a, b):
    print("交换前：a =", a, ", b =", b)
    a, b = b, a
    print("交换后：a =", a, ", b =", b)
exchange(1, 2)  # 交换前：a = 1 , b = 2  交换后：a = 2 , b = 1

# 字符串反转输出

def reverseString(string):
    listArr = string.split(" ")
    newStr = listArr[::-1]  # 反转列表
    print(" ".join(newStr) + "!")  # ['world', 'hello']

reverseString("hello world")



# for else
# for 变量 in 数据:
#   循环体
# else：
# 循环正常结束后



# range函数 用于生成一个有序的数字序列。它是一种可迭代对象
# range(start,end)
# range(start,end,step)  start默认值为0  end不包含在内  step默认值为1
# range(5) 生成0到4的数字序列

print(list(range(5)))  # [0, 1, 2, 3, 4]
print(list(range(1,5))) # [1, 2, 3, 4]
print(list(range(2,10,2))) #[2, 4, 6, 8]

# 通过range 函数生成的内容不可变  但是可以通过索引访问
# 验证一下
rangeNumbers = range(5)
print("rangeNumbers>>",rangeNumbers[0])  # 0
# rangeNumbers[0] = 10  # TypeError: 'range' object does not support item assignment
# rangeNumbers.append(6)  # AttributeError: 'range' object has no attribute 'append'
# range对象是不可变的，不能直接修改其内容。
# range对象的长度可以通过len()函数获取
print("rangeNumbers length>>",len(rangeNumbers))  # 5
# range对象的迭代器可以通过iter()函数获取
rangeIterator = iter(rangeNumbers)
# 迭代器可以通过next()函数获取下一个元素
print("rangeIterator>>",next(rangeIterator))  # 0
# range 转list
# range 对象本身不会一次性生成所有的数字，而是根据需要动态生成。
# 当 list() 函数调用时，它会通过 range 对象的迭代器逐个获取元素。
# 每次迭代获取一个元素，并将其添加到新创建的列表中。
# 当 range 对象的所有元素都被迭代完成后， list() 函数返回最终生成的列表。
# 在内部，list() 函数会调用 range 对象的__iter__() 方法来获取一个迭代器。然后，它会通过迭代器的 __next__() 方法逐个获取元素，直到迭代器抛出 StopIteration 异常，表示迭代结束。







# enumerate 枚举函数  通常用取索引

# print(list(enumerate(['1','2','3'])))  [(0, '1'), (1, '2'), (2, '3')]

names = ['peter','tome','jerry']

for name,index in enumerate(names):
    print('index:'+index+"    name：",name)
else:
    print('end')

# zip函数  可以接受任意多个 序列作为参数  返回一个元组

person = ['peter', 'tome', 'jerry']
ages = [20, 25, 30]

personDesc = zip(person, ages)

print(list(personDesc))  # [('peter', 20), ('tome', 25), ('jerry', 30)]

print(type(personDesc))  # <class 'zip'>

for name,age in zip(person, ages):
    # print(f"Name: {name}, Age: {age}")
    print("Name: {}, Age: {}".format(name, age))

# zip对象只能迭代一次。也就是说，如果你尝试再次迭代一个已经迭代过的zip对象，将会得到一个空列表。

# zip对象不支持索引操作。也就是说，你不能直接通过索引来访问zip对象中的元素。

# zip对象不支持切片操作。也就是说，你不能对zip对象进行切片操作来获取其中的一部分元素。






# reversed 函数  反转  返回一个迭代器

def reverseList(arr):
    reversedArr = reversed(arr)
    for item in reversedArr:
        print(item)
reverseList([1, 2, 3, 4, 5])  # 5 4 3 2 1

# 支持的数据类型 str  range  list tuple  不支持对 set dict的反转

# 你也可以自定义一个属性  实现了 __reversed__() 或者 __len__() + __getitem__()
 
class MyList:
    def __init__(self,data):
        self.data = data
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, index):
        return self.data[index]
    
    
newList = MyList([1, 2, 3, 4, 5])

print("newList>>>",list(reversed(newList)))





# while 循环
def whileLoopExample():
    count = 0
    while count < 5:
        print("Count is:", count)
        count += 1
    print("Loop ended.")
whileLoopExample()  # Count is: 0  Count is: 1  Count is: 2  Count is: 3  Count is: 4  Loop ended.

# continue 和 break  
def breakDemo(num):
    i = 0
    while(i < num):
        i+=1
        if i % 2 == 0:
            print("数字》》",i)
        elif i == 7:
            break  #推出循环
        else:
            continue  # 跳出当前循环进入下一次循环
        
breakDemo(10)

# 循环输出一个等腰三角形
def printTriangle(rows):
    for i in range(0, rows + 1):
        # 打印空格
        for j in range(rows - i):
            print(" ", end="")
        # 打印星号
        for k in range(2 * i - 1):
            print("*", end="")
        print()  # 换行
        



# 第n行输出 2 * n - 1个*

def onlyPrint(row):
    for i in range(2 * row -1):
        print('*',end="")
        
def printTriangle2(nums):
    for num in range(nums + 1):
        for i in range(nums - num):
            print(' ',end="")
        onlyPrint(num)
        print()
        
# printTriangle2(5)
        


    



