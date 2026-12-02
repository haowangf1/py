

#lambda 真正常用的场景是：临时传一个简单函数给另一个函数：
#定义式： lambda 参数列表: 表达式
#匿名函数有个限制，就是只能有一个表达式，不用写return，返回值就是该表达式的结果。

l = list(map(lambda x : x*x,[1,2,3]))
print(l)

students = {'wanghao':60,'xiaomign':44,'chenyansong':90}
#遍历字典时，默认取到的是键。 所以这里的 item 是 "wanghao" 这样的字符串，`item[1]` 取的是姓名的第二个字符，排序依据就成了字符。
res  = sorted(students,key=lambda item:item[1])
print(res)
#如果想按分数从低到高排序，用 .items() 获取 (姓名, 分数)：
newres = sorted(students.items(),key = lambda item:item[1])


#多种写法
lambda x: x * x          # 一个参数
lambda a, b: a + b       # 多个参数，用逗号分隔
lambda: 42              # 没有参数
lambda x: x if x > 0 else -x   # 表达式中可以包含条件

