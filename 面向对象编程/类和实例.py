


class student:
    def __init__(self,name,job):
        self.name = name
        self.job  = job

    def printstudentname(self):#必须写self
        print(self.name)#必须写self.


wanghao = student("wanghao","coder")
print(wanghao)
print(wanghao.__dict__)

#Python 的普通自定义对象通常有一个属性字典 __dict__
#所以 wanghao.age = 29 可以理解为在对象定义完成后，对这个对象的属性字典里增加一条记录。字典可能扩容，但并不是像 C++ 那样修改类的成员布局，也不影响其他实例
#为什么这样设计？为了运行时的灵活性：可以按需要给对象添加数据。实际上，在 __init__ 中写 self.name = name，用的也是这个机制。
wanghao.age = 29
print(wanghao.age)
print(wanghao.__dict__)
print(wanghao.name)

print(wanghao.name)