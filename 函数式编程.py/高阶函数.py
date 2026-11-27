from functools import reduce

#函数可以当成参数传递
def cal(a,b,f):
    return f(a)+f(b)
print(cal(-1,-2,abs))




#map
#map = 映射：按照一个规则，把每个输入对应到一个输出。例如平方映射：`1 → 1`、`2 → 4`、`3 → 9`。
#map得到一个迭代器Iterator，是惰性加载的，需要next迭代
def calres(x):
    return x*x
r = map(calres,[1,2,3])
print(list(r))# r是一个Iterator，Iterator是惰性序列，因此通过list()函数让它把整个序列都计算出来并返回一个list。




#reduce
# reduce = 把上一次的结果和下一个元素继续计算，最终合成一个结果
def calreduce(x,y):#reduce必须函数接受两个参数
    return x*y
red = reduce(calreduce,[1,2,3])
print(red)





#filter
#filter得到一个迭代器Iterator，是惰性加载的，需要next迭代
def fil(x):
    return x % 2==0
resfil = filter(fil,[1,2,3,4])
print(list(resfil))



#sort
#C++ 的 std::sort，它接收“比较两个元素”的函数，而 Python 的 key 只作用于排序数据得到结果，然后对结果排序，不定义如何排序
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]
def sort_byscore(item):
    return item[1]
print(sorted(L,key = sort_byscore))#这里必须写 key=