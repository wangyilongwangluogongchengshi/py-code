"""
object 类是所有类之父
"""
# 类的基本书写

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sayHello(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    
    
# person1 = Person("Alice", 30)
# print(person1.name)
# print(person1.age)
# print(person1.sayHello())




# get和set
# 通过通常用get或者set去获取或者修改 私有属性
# 属性、私有属性
# __ 属性 构成私有属性
# 私有属性 通过在属性前面加__属性   实现私有属性


class PersonWithGetSet:
    def __init__(self,name,hobby,age):
        self.name = name
        self.age = age
        self.__hobby = hobby
        
        
    def getHobby(self):
        return self.__hobby
    
    def setHobby(self,newhobby):
        if newhobby == self.__hobby:
            raise ValueError('修改的姓名和原始姓名一样了')
            return
        self.__hobby = newhobby
        
"""
person2 = PersonWithGetSet('张三','打篮球',20)
# print("person2>>",person2.__hobby)  # 如果你这么访问 他会报错 这个对象中不存在该属性，，他其实在类的内部把他改名字了 所以不访问不到
print(person2.getHobby()) # 打篮球
person2.setHobby('踢足球')
print(person2.getHobby()) # 踢足球

"""






# getter和setter

# @property 把一个方法“伪装成属性”，调用时不用加括号，通常用于定义只读属性、计算属性、或者属性访问控制（校验、延迟计算等）。


class PersonWithGatter:
    def __init__(self,name,hobby,age):
        self.name = name
        self.age = age
        self.__hobby = hobby
        
    @property
    def hobby(self):
        # 当访问属性的时候  会触发这里
        print("访问到gatter了")
        return self.__hobby
    
    @hobby.setter
    def hobby(self,payload):
        # 当设置值的时候会走到这里
        print("设置value了")
        if payload is None:
            raise ValueError('值不能为空')
        self.__hobby = payload
        
"""

person3 = PersonWithGatter('张三','打篮球',20)

print(person3.hobby)
person3.hobby = '踢足球'
print(person3.hobby)

"""






# 实例方法 def   类方法 @classmethod     静态方法 @staticmethod    私有方法 __方法__
# 静态方法 不依赖类的属性  只是做一些utile
# 类方法  只需要访问类属性

class MyDemo:
    name = 'zhangsan'
    def __init__(self,val):
        self.val = val
    # 实例方法
    def sayValue(self):
        print(self.val)
        
    # 静态方法
    @staticmethod
    def static_method():
        print('我是')
        
    # 类方法
    @classmethod
    def class_method(cls):
        print(cls.name)
    
    def __setValue__(self,val):
        self.val = val
    





# 类的继承
# 儿子继承了父亲之后儿子  实例化后的对象  访问属性或者方法 会先访问儿子的 如果儿子没有再去找父亲的

class PersonDemo:
    def sayHello(self):
        print(f'hello my name is {self.name}')


class Person1(PersonDemo):
    def __init__(self,name):
        self.name = name
        
    def cary(self):
        print('呜呜呜呜')
        

zhangsan = Person1('张三')

zhangsan.cary()
zhangsan.sayHello()


# super
# 调父类构造器	super().__init__(...)	继承初始化逻辑
# 调父类普通方法	super().method()	在子类扩展或复用父类逻辑
# 避免硬编码类名	相比 ParentClass.method()	更通用、适配多重继承
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} 在叫")


class Dog(Animal):
    def __init__(self, name,breed):
        super().__init__(name)
        
    def speak(self):
        super().speak()  # 可选，调用父类的方法
        print(f"{self.name}（{self.breed}）：汪汪！")


# 类的 __str__   __len__   __getitem__
class UserGroup:
    def __init__(self,name,users):
        self.name = name
        self.users =users
        
    def __str__(self):  # 当打印实例的时候会运行该方法
        return f"这是{self.name}组，有这些用户：{list(self.users)}"
    
    def __getitem__(self,index):  # 当访问实例的方式是这样的时候 会触发这个方法  g[0]
         return self.users[index]
     
    def __len__(self):  # 当这么访问实例的时候 会出发len(p)
        return len(self.users)
    
    
p = UserGroup("前端开发",["张三","张三","张三","张三"])
print(p)

print(len(p))
print(p[0])




# 多态
# 多态就是同一种调用方式 不通的结果
class Dog:
    def speak(self):
        print('dog wang wang wang')
        
        
class Cat:
    def speak(self):
        print('cat 喵喵喵')
        
        
dog = Dog()
cat = Cat()

def speak(ins):
    ins.speak()
    
speak(dog)
speak(cat)




# 单例模式
class Single:
    __instance = None
    
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__init__()
        return cls.__instance


# 观察者模式



# 发布订阅模式




