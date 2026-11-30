#py用 '__'双下划线来标识属性是类的private属性，类外不可访问


class woker:
    def __init__(self,name,age,score):
        self.__name = name
        self.__age = age
        self.score = score   

    def getname(self):
        return self.__name   

    def setage(self,age):
        if age>200:
            print("age is not allow!")
        self.__age = age

w = woker('wanghao',29,99)
#print(w.__name)       #访问 __变量不被允许 
print(w._woker__name)  #实际上这个私有属性可以用这种方式访问，py不严格限制，全靠自觉
w.__name = "chenyansong"#表面上看，外部代码“成功”地设置了__name变量，但实际上这个__name变量和class内部的__name变量不是一个变量！
print(w.__name)         #内部的__name变量已经被Python解释器自动改成了_woker__name，而外部代码给bart新增了一个__name变量。当前打印和getname返回的是两个不同变量的值：
print(w.getname())
print(w.score)
w.setage(201)