# partial 意思是“部分”，这里指提前提供函数的一部分参数，剩下的以后调用时再提供。
#Python 提供它，是为了方便地生成带预设参数的可调用对象，省去重复写包装函数。

from functools import partial


def add(a,b):
    return a+b

add10  = partial(add,a = 10)#py允许参数传值按 关键字参数 形式传值，但是如果参数定义不是dict，函数内部不会自动收集为dict
add9 =  partial(add,b = 9)

print(add10(b = 1))#这里需要明确用 关键字 参数形式传值给b 不然他默认传给 a
print(add9(1))