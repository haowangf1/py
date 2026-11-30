
"""
Python 不需要声明 virtual,子类直接定义同名方法，就能重写父类方法。而且是  override,不是 overwrite。
可以先理解为:Python 的普通实例方法默认就具有 C++ 虚函数那样的动态调用效果，根据实际对象选择方法。
另外，父类的方法仍然存在，子类可以通过 super().函数名 调用它
另外，普通实例方法必须显式定义第一个参数，用来接收当前对象，约定叫 self,不可是空的参数列表
"""

"""
Python 多态靠运行时按方法名查找实现。
调用 obj.run() 时，根据 obj 的实际类型查找 run:子类有就用子类的，没有就沿继承顺序找父类。
查找时依据的是名字 run,不靠参数列表区分方法,所以子类写了同名方法,即使参数不同,也会覆盖父类方法。

过程分两步：
1. 按名字找到方法。
2. 调用时检查参数是否匹配，不匹配就报 TypeError,不会退回父类找另一个版本。
所以，能 override 不代表参数兼容；想让多态调用正常工作，仍应保持调用方式兼容。 
"""

class animal:
    def __init__(self):
        self.speed = 99

    def run(self):
        print(f"animal is run speed is {self.speed}")

class dog(animal):
    def run(self):
        print(f"dog is run speed is {self.speed}")

class cat(animal):
    def run(self):
        print(f"cat is run speed is {self.speed}")

class man(animal):
    def run(self,age,name):
        super().run() #可以用super调父类接口
        print(f"man is run,age is{age},speed is{self.speed}")

class robot:
    def run(self):# 因为 rob.run() 会自动把 rob 自身作为第一个参数传进去，即使方法内部不用它，也需要一个参数来接收：
        print('robot is run')

"""
Python 是动态类型语言，C++ 是静态类型语言。
- Python：类型属于对象，变量可以先后指向不同类型的对象。
- C++：变量的类型在编译时确定，之后不能改变。
"""
def runanimals(animal):#py是动态类型语言，函数参数只是一个名称，不指定类型，默认不会在传参时检查参数类型，但执行具体操作时仍然会检查是否支持。
    animal.run()

ani = animal()
dog  = dog()
cat  = cat()
rob = robot()

runanimals(ani)
runanimals(dog)
runanimals(cat)
runanimals(rob)#这个函数不检查 入参 是不是 animal，只要求它能调用 run(),这里是使用了鸭子类型

m = man()
m.run(29,'wanghao')#查找时依据的是名字 run,不靠参数列表区分方法,子类写了同名方法,即使参数不同,也会覆盖父类方法