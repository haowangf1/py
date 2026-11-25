import math

def calculate(arg):
    if arg == 10:
        print("arg is 10")
    else:
        return math.sqrt(arg),math.sqrt(arg*2)

    
print(calculate(81))
print(type(calculate(81)))#<class 'tuple'> 多个返回值以元组的形式返回


def cal(x,n=4):#可以有默认参数
    s = 1
    while(n>0):
        n=n-1
        s = s*x
    return s

print(cal(10))



def append(L=[]):
    L.append("END")
    return L

print(append())
print(append())#两次
print(append([1,2,3]))

#可变参数
def functoadd(*nums):#*是会收集多个元素形成元组，所以[1,2,3]只会被当作元组的一个元素，for循环只执行一次
    res =0
    for num in nums:
        res  += num
    return res
print(functoadd([1,2,3]))


