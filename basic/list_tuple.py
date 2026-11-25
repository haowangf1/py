#list类似vector是个内置动态数组类型，但是list可以放不同类型的元素
a = ["hello",1997,True]
print(a[0])
print(a[1])  
print(a[2]) 
#py切片包含起点不包含终点  0：2是0和1  
print(a[0:2])
print(a[0:3])
print(type(a))
print(type(a[0]))
print(type(a[1]))
print(type(a[2]))
a.pop()#删除最后一个元素    
print(a)
a.append("world")#添加元素
print(a)
a[0] = "hi" #修改元素
print(a)
b = ["hello",1997,True,[2024,6,5]]
print(b[3][0])#访问嵌套列表的元素
strlist = ["c","b","a"]
strlist.sort()#排序
print(strlist)



#tuple元素不可变，但是tuple可以包含list，list是可变的
time = (2024,6,5,12,30,0)#元组
print(time[0])
print(time[1:4])
print(type(time))
man = ("tom","aim",["baby","girl"])#元组中可以包含列表
print(man[2][0])#访问元组中列表的元素
man[2][0] = "baby boy"#修改元组中列表的元素
#man[0]= "jerry"#元组中元素不可变 不能修改