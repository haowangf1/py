
#在函数中返回函数
#lazy_sum中又定义了函数sum，并且，内部函数sum可以引用外部函数lazy_sum的参数和局部变量，
# 当lazy_sum返回函数sum时，相关参数和变量都保存在返回的函数中，这种称为“闭包（Closure）
def lazy_sum(*nums): 
    def sum():
        res = 0
        for num in nums:
            res+=num
        return res
    return sum

f = lazy_sum(1,99)
print(f())
print(f())


#闭包 
#闭包可以理解为，把函数和它依赖的外部变量一起封装起来。 英文叫 closure，函数即使离开了定义它的环境，仍能访问这些变量。
def make_add(n):
    def add(x):
        return x+n
    return add

addf = make_add(10)  #这个10跟add函数形成一个闭包，被记住
print(addf(1))
print(addf(9))


#nonlocal关键字
def counter_maker():
    n = 0
    def counteradd():
        #函数内部只要对 n 赋值，Python 默认就把它当作当前函数的局部变量。
        #不加 nonlocal 时，右边的 n + 1 会读取一个还没赋初值的局部变量，因此报错。
        nonlocal n 
        n+=1
        return n
    return counteradd
c = counter_maker()
print(c())
print(c())


#返回函数的用途
#常见用途有：
#保存配置——比如 add10 记住固定加 10。
#保存状态——比如计数器记住上次计到几，每调用一次继续加一。
#包装其他函数——比如给函数加上日志、计时功能，Python 的装饰器经常用闭包实现。
#结合 C++ 来理解，闭包有点像一个小对象，既保存数据，又提供操作这些数据的行为。
# 如果用类实现计数器，就是成员变量保存计数、成员函数负责加一。闭包能用较短的代码实现类似效果。