# 组合数据类型包括这几种  list(列表)  tuple(元组)  set(集合)  dict(字典)


# list
listArr = [0,2,3,4]
listArr.append(5) # 结尾增加
listArr.insert(1, 9) # 在第一位置插入9
del listArr[0] # 删除第几位
# del listArr [1:2] # 删除第1位到第2位之间的元素
listArr.remove(4) # 按照值移除
listArr.pop() # 弹出最后一位
listArr.sort(reverse=True) # 排序
listArr.index(3) # 找到元素在list中第一次出现的索引

listArr.extend([4,5,6])
listArr.reverse() #list 反转
listArr.count(2) #记录元素出现了多少次
listArr2 = listArr.copy() # 浅复制
print("listArr>>",listArr)
#  列表推导式
squares = [x**2 for x in listArr]
print("squares>>",squares)





# tuple 有序的 不可变的

tupleArr = (1,2,3,4,5)
tupleArr.count(1) 

tupleArr.index(2)
# 函数的多个返回值

def get_user():
    return ("张三", 18)

name, age = get_user()
print(name, age)

# 元素做字典的key

location = {(25.04, 121.56): "台北", (39.9, 116.4): "北京"}
print(location[(25.04, 121.56)])







# set 集合  无序唯一
# 快速list去重

arr = [1,2,3,1,2,3]

uniqueSet = set(arr)
print(list(uniqueSet))

a_friends = {"张三", "李四", "王五"}
b_friends = {"李四", "王五", "赵六"}

common = a_friends & b_friends
print("共同好友：", common)

s = {1, 2, 3}
t = {2, 3, 4}

s.add(5)                # {1, 2, 3, 5}
s.update([6,7])         # {1, 2, 3, 5, 6, 7}

s.remove(3)             # {1, 2, 5, 6, 7}
s.discard(10)           # 不报错，10 不在集合中

print(s.pop())          # 随机弹出一个元素
print(s.copy())         # 浅复制集合

print(s.union(t))       # 并集 {1,2,3,4,5,6,7}
print(s.intersection(t))# 交集 {2,3}
print(s.difference(t))  # 差集 {1,5,6,7}





# dict 键值对结构  在jS中我们加对象
d = {"name": "张三", "age": 20}
d["age"] = 21            # 修改值
d["gender"] = "男"       # 添加键值对
del d["name"]            # 删除键

# get
print(d.get("name"))       # 张三
print(d.get("gender", "未知"))  # 未知

# keys, values, items
print(list(d.keys()))      # ['name', 'age']
print(list(d.values()))    # ['张三', 18]
print(list(d.items()))     # [('name', '张三'), ('age', 18)]

# update
d.update({"age": 20, "city": "北京"})
print(d)  # {'name': '张三', 'age': 20, 'city': '北京'}

# 遍历
for k, v in d.items():
    print(k, v)


listDict = [
    {"name":"zhangsan"},
    {"name":"tom"},
    {"name":"peter"}
]
    
squared = {item['name']: index for index,item in enumerate(listDict)}

print("squared>>",squared)


# 字典 + 列表 + 推导式

students = [
    {"name": "张三", "age": 18},
    {"name": "李四", "age": 20},
    {"name": "王五", "age": 19}
]

ages = [s["age"] for s in students]
average_age = sum(ages) / len(ages)
print("平均年龄：", average_age)


# in 关键字 用于判断 某个元素是否存在于一个组合数据类型中

lst = [1, 2, 3]
print(2 in lst)        # True
print(5 in lst)        # False

#  按照students的age进行排序

sortStudents  = sorted(students,key=lambda x:x['age'])

print('sortStudents>>',sortStudents)



# 栈和队列






