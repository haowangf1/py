
#装饰器：主要是为了复用“很多函数都需要的附加功能”，比如打印日志、计时、检查权限。


#定义一个日志装饰器
def log(func):
    def wapper(*locs,**kv): #从调用时传入参数的方式来说，`*args, **kwargs` 覆盖了全部两类——位置参数和关键字参数。
        print(f"function name is {func.__name__}")
        return func(*locs,**kv)
    return wapper


# @log 就是把下面定义的函数当做参数给log函数 ，再用返回的 同名新函数 替换原来的名字。
#为什么 def log(func)入口没定义参数(*locs,**kv)内部能接收：log和 wapper 是两次独立的函数调用，各自接收自己的参数。 locs、`kv` 是之后调用 wapper 时才传入的。
#以下操作就是两个步骤的合并：
#步骤1
# def printtime(a, b):
#    print(f"now is {a+b}")
#步骤2
#printtime = log(printtime)
@log
def printtime( a,b ):
    print(f'now is {a+b}')
printtime(3,61)




#带参数的装饰器
def log(text):
    def decorator(func):
        def wrapper(*args, **kw):
            print('%s %s():' % (text, func.__name__))
            return func(*args, **kw)
        return wrapper
    return decorator

@log('execute')
def now():
    print('2024-6-1')
