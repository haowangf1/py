import math

#大类上，py参数就分两类
#f(10, 20)       # 位置参数，按顺序对应
#f(a=10, b=20)   # 关键字参数，按名字对应
#func(*args,**kv)就可以接受任意py函数参数，*和**都能收集任意数量对应类型参数

def calculate(arg):
    if arg == 10:
        print("arg is 10")
    else:
        return math.sqrt(arg),math.sqrt(arg*2)

    
print(calculate(81))
print(type(calculate(81)))  #<class 'tuple'> 多个返回值以元组的形式返回



#默认参数
def cal(x,n=4):
    s = 1
    while(n>0):
        n=n-1
        s = s*x
    return s
print(cal(10))



#默认参数自动赋值累加
def append(L=[]):
    L.append("END")
    return L
print(append())
print(append())  #这里 L=[]初始化后会被记住
print(append([1,2,3]))


#可变参数
def functoadd(*nums):  #*是会收集多个元素形成元组（tuple），所以[1,2,3]只会被当作元组的一个元素，for循环只执行一次
    res = 0
    for num in nums: #如果调用为functoadd([1,2,3]  函数内部收到  nums = ([1, 2, 3],)  # 元组里只有一个元素：一个列表
        res  += num
    return res

print(functoadd(*[1,2,3]))#*[1, 2, 3] 在函数调用中，是把列表展开成三个独立的位置参数，位置参数，就是调用函数时，靠“排列顺序”来对应函数参数的传参方式



#关键字参数
def person(name,age,**kv):#只要满足 **参数名 即可，不强制kv，*和**都能收集任意数量对应类型参数
    print('name',name,'age',age,'other',kv)
person('haowang',29,job='coder',mum='xuliangzhi') #'job': 'coder'是字典内部的写法，而函数调用： 参数名=值。
                                                  #**kv 把额外的关键字参数 job='coder' 收集成字典：kv = {'job':'coder'}
person('haowang',29,**{'job':'coder'}) #如果你已经有一个字典，就在调用时用 **展开


#关键字参数的注意之处
def f(a):
    print(a)
f(a=10)  #这里py允许按关键字参数方式给函数传参，但是定义处a不是关键字参数，所以函数内部不会收集为键值对

def g(**kwargs):
    print(kwargs)
g(a=10)  # kwargs 得到字典 {'a': 10},函数内部会收集为键值对



#命名关键字参数
def person(name,age,*,city='beijing',job):
    print('name',name,'age',age,'city',city,'job',job)
person('chenyansong',30,city='shanghai',job='js')


#这5种参数都可以组合使用。但是请注意，参数定义的顺序必须是：必选参数、默认参数、可变参数、命名关键字参数和关键字参数。
def f1(a, b, c=0, *args, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'args =', args, 'kw =', kw)