
#dict
#字典 就是C++的map，key-value的形式，key是唯一的，value可以重复
#key必须是不可变类型 不能是list，dict，set等可变类型
studentsocre = {"Tom": 90, "Jerry": 80, "Spike": 70}
print(studentsocre["Tom"])
print(studentsocre.get("Tom"))#使用get方法获取元素可以避免key不存在时报错，返回None
studentsocre.pop("Tom")#删除元素
print(studentsocre)
studentsocre.pop("Jerry")
print(studentsocre)
studentsocre["Spike"] = 100#修改元素
print(studentsocre)
jobsalary= {"haowang":5000, "xiaowang":6000, "xiaoli":7000}
print(jobsalary["haowang"])


#set
#set 跟dict唯一的区别是set没有key-value的形式，只有value，set是无序的，set中的元素是唯一的，不能重复
numsset = {1,1,2,3,4,5}#自动去重
print("numsset:", numsset)
namesset  = set(["", "Bob", "Alice", "Grace"])#可以用set()函数将列表转换为集合
print("namesset:", namesset)
namesset.add("Tom")#添加元素
namesset.remove("Bob")#删除元素
print("namesset:", namesset)
set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
set3 = set1.union(set2)#并集
print("set1.union(set2):", set3)
set4 = set1.intersection(set2)#交集
print("set1.intersection(set2):", set4)
set5 = set1.difference(set2)#差集
print("set1.difference(set2):", set5)

#总结
#set不重复，不可下标访问，但是访问效率高，list可以重复，可以下标访问，但是访问效率低，set适合做去重，list适合做有序的集合
