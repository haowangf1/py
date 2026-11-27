


#列表元素可以按照某种算法推算出来，那我们是否可以在循环的过程中不断推算出后续的元素呢？这样就不必创建完整的list，从而节省大量的空间
g =  (x*x for x in range(10))#这是个生成器 而不是一次性生成所有元素
for n in g:
    print(n)

#普通列表生成式
#L = [x * x for x in range(10)]


#函数构造生成器
#跟 C 的 return 对比：
#- return：交出结果，函数结束。
#- yield：交出一个值，函数暂停，下次可以从这里接着执行，也就是继续迭代。
def res():
    a = 1
    while a < 10:
        yield a
        a+=a 
    return

resgen = res()
# for n in resgen:
#     print(n)


print(next(resgen))
next(resgen)