
#isinstance(对象, 类)：判断对象是否属于这个类或它的子类。
class Animal:
    pass

class Dog(Animal):
    pass

a = Animal()
d = Dog()

print(isinstance(d, Dog))     # True：狗是狗
print(isinstance(d, Animal))  # True：狗也是动物
print(isinstance(a, Dog))     # False：动物不一定是狗


"""
Python用于允许程序在运行时,动态决定操作哪个属性的内置函数

| 函数 | 作用 | 等价的常规写法 |
| `getattr(obj, 'name')` | 获取属性 | `obj.name` |
| `setattr(obj, 'name', '张三')` | 设置属性 | `obj.name = '张三'` |
| `hasattr(obj, 'name')` | 判断属性是否存在 | — |
| `delattr(obj, 'name')` | 删除属性 | `del obj.name` |
"""

class student:
    def __init__(self):
        self.name = "wanghao"
        self.age = 29

s = student()

print('please input the  filed you want to ask')
filed = input()
res = getattr(s,filed) #运行时,动态决定操作哪个属性
print(res)


print('please input the  filed you want to change')
filed = input()
print('please input the  value you want to change to')
value = input()
setattr(s,filed,value) #运行时,动态决定操作哪个属性
#print(s.filed)#s没有这个成员
print(getattr(s,filed))
