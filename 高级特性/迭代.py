#迭代
#py的迭代抽象程度高于C语言，只要是可迭代对象，都可以用for循环来迭代

d = {'name':'wanghao','job':'coder','age':'29'}

#迭代key
for key in d:
    print(key)

#迭代value
for v in d.values():
    print(v)

#迭代key和value
for k,v in d.items():#需要用items()才能得到键值对
    print(k,v)

#同时迭代索引和值
strings  = ['a','b','c']
for i,str in enumerate(strings):
    print(i,str)