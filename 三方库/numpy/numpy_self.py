"""
NumPy 可以理解为：提供“适合数学计算的数组”，不用逐个写循环，就能处理一整组数。


np.array(object, dtype=None, *, copy=True, order='K',subok=False, ndmin=0, like=None)
需要关注的几个参数,用关键字参数定义,np.array(数据, dtype=元素类型, ndmin=最少维度数)
"""









"""
1. NumPy 数组与 list、tuple 的区别
类型	示例	特点
list 列表	[1, 2, 3]	可修改，能混合存不同类型
tuple 元组	(1, 2, 3)	元素不可重新赋值，能混合存不同类型
NumPy 数组	np.array([1, 2, 3])	通常可修改，元素统一类型，适合批量数学运算
"""

import numpy as np

l = list(range(1, 5))
print(l*2)  # [1, 2, 3, 4, 1, 2, 3, 4]

a = np.array([1,2,3])
print(a*2)  # [2 4 6]

l = [1,2]+[3,4]
print(l)  # [1, 2, 3, 4]

a = np.array([1,2]) + np.array([3,4])
print(a)  # [4 6]
















"""
第一节补充，np.array()的第一个参数类型导致的差异
一层列表创建一维数组，嵌套列表创建二维数组。 它们传给 np.array() 的都只有一个参数
即使只有一行，多一层括号也有区别：
"""
np.array([1, 2, 3]).shape      # (3,)：一维，3个元素
np.array([[1, 2, 3]]).shape    # (1, 3)：二维，1行3列
np.array([[1], [2], [3]]).shape # (3, 1)：二维，3行1列













"""
2. np.array()：把列表等数据转换成数组
x = np.array([1.0, 2.0, 3.0])
返回的 x 是 NumPy 的 ndarray(n-dimensional array) 对象，已经不是列表了

一层列表创建一维数组，嵌套列表可以创建二维数组,
二维数组需要用 [ [],[] ]传给 array,array第二个参数是 dtype
"""

a = np.array([1, 2, 3])
print(type(a))  # <class 'numpy.ndarray'>

a = np.array(tuple(range(1, 5)))
print(type(a))  # <class 'numpy.ndarray'>]

# a = np.array([1,2,3], #这种写法是错的  二维数组需要用 [ [],[] ]传给 array，array第二个参数是 dtype，表示数据类型
#              [4,5,6])
# print(a)  # [[1 2 3]

a = np.array([[1,2],[3,4]])
print(a)  # [[1 2]
          #  [3 4]] 
          #这是二维数组，可以当作一个 2 行 2 列的矩阵来理解。








"""
3. shape:查看数组的形状
shape 是属性，不是函数，所以后面没有 ()。 返回值是一个普通 Python 元组。
另外两个常见属性：
W.ndim      # 有几个维度
W.dtype     # 元素类型，例如 float64

可以在创建时指定元素类型：
x = np.array([1, 2, 3], dtype=np.float64) # dtype 参数表示：把元素存成64位浮点数
"""
a = np.array([[1,2],[3,4]])
print(a.shape)  # (2, 2)
print(a.ndim)   # 2
print(a.dtype)  # int64
a = np.array([[1,2],[3,4]], dtype=np.float64)
print(a.dtype)  # float64









"""
4. zeros()、`ones()`：按形状创建数组
如：
b = np.zeros((2, 3)) #参数 (2, 3) 是一个元组，指定 2 行、3 列；返回全为 0 的数组：
[[0. 0. 0.]
 [0. 0. 0.]]
"""

onea =  np.ones((3,4),dtype=int) # (3,4)是一个元组，3行4列，全为1
print(onea)

z =np.zeros(3)
print(z) # 一维，3个0










"""
5. 随机数:
代码分两步：
-第一步：
rng = np.random.default_rng(42)
- np.random:NumPy 中处理随机数的模块。
- default_rng()：创建一个随机数生成器。
    -default_rng 可以拆成两部分：
        - default:默认的。
        - rng:Random Number Generator 的缩写，意思是“随机数生成器”。
所以 default_rng() 就是：创建一个使用默认算法的随机数生成器
- 42:随机种子(seed)，用于确定随机数生成器的初始状态。
    用相同的种子重新创建生成器，按相同顺序调用，就能得到相同的随机数：
    rng1 = np.random.default_rng(42)
    rng2 = np.random.default_rng(42)
    print(rng1.normal())  
    print(rng2.normal())# 两次输出相同
    42 本身没有特殊含义，换成 1、`123` 等也可以；不同种子通常会产生不同的随机数序列。
    如果不需要复现结果，可以不传：
    rng = np.random.default_rng()


-第二步：
然后调用生成器的方法：
W = rng.normal(0, 0.1, (2, 3))
三个参数依次表示：
    -0	正态分布的均值,数据集中在0附近
    -0.1	标准差，控制数据的分散程度
    -(2, 3)	返回数组的形状:2行3列,共6个数


也可以写成更直观的关键字参数形式：
W = rng.normal(loc=0, scale=0.1, size=(2, 3))
这些数不是限定在 -0.1 到 0.1 之间,只是通常集中在0附近。 
"""

rng = np.random.default_rng(42)
w = rng.normal(0,0.2,(3,4))
print(w)
print(type(w))


XW = rng.normal(loc=0, scale=0.1, size=(2, 3))#也可以用关键字参数传值










"""
6.数组运算

矩阵相乘的维度规则是:
(m, n) @ (n, p) → (m, p)，中间两个维度必须相同。
"""
#ndarray按元素进行运算
a = np.array([1,2,3])
b =  np.array([2,2,2])
print(a+b)
print(a-b)
print(a/b)
print(a*b)


xw = np.array([1,2])#(m, n) @ (n, p) → (m, p)，中间两个维度必须相同。
yw = np.array([[2],
               [2]])
print(xw @ yw)

xw = np.array([[1,2], #(m, n) @ (n, p) → (m, p)，中间两个维度必须相同。
               [1,2]])
yw = np.array([[2],
               [2]])
print(xw @ yw)



















"""
7. 索引、变形、转置
"""

w = np.array([[1,2],
              [3,4]])
print(w[1,1])#1行 1列
print(w[0,:])#0行所有列
print(w[:,1])#所有行，1列


w = np.array([1,2,3])
print(w)
print(type(w))
print(w.reshape(3,1)) #变为三行 一列

#注意：`reshape()` 不会直接改变 w 的形状，需要接住返回值：
print(w)
x = w.reshape(3,1)
print(x)
print(w.T)#专置








"""
8.维度
ndmin=2 指有两个维度 行列, 而不是固定几行几列
"""
print("8.维度")

input_list = [1,2,3]

a_dim1 =  np.array(input_list)
print(a_dim1.shape)#(3,) 一维度，三个元素
print(a_dim1)#[1 2 3]

a_dim2 =  np.array(input_list,dtype=int,ndmin=2)
print(a_dim2.shape)#(1, 3)二维，一行三列
print(a_dim2)#[[1 2 3]]

print(a_dim2.T.shape)#(3, 1) 二维，三行一列


"""
[[1]
 [2]
 [3]]
"""
print(a_dim2.T) 













"""
9.常用计算函数
表中x是指一个 ndarray
| 接口 | 含义 | 用途 |
|---|---|---|
| `np.exp(x)` | 对每个元素计算 e^x | sigmoid 激活 |
| `np.maximum(0, x)` | 每个元素与0比较,取较大值，也就是把所有小于 0 的元素变成 1,其他元素保持原值。返回新数组,原数据不变 | ReLU 激活 |
| `np.sum(x)` | 所有元素求和 | 汇总计算结果 |
| `np.mean(x)` | 所有元素求平均 | 计算平均损失 |
| `np.argmax(x)` | 找到最大值的位置 | 判断概率最大的输出节点位置 |
"""

w = np.array([1,2,3])
print(np.exp(w)) #[ 2.71828183  7.3890561  20.08553692]

print(np.maximum(1,w))#[1 2 3] 
w = np.array([-2, 0, 1, 3])
print(np.maximum(1, w))  # [1 1 1 3] #也就是把所有小于 1 的元素变成 1，其他元素保持原值。返回新数组,原数据不变。

print(1/(1+np.exp(w)))#[0.88079708 0.5        0.26894142   0.04742587]

print(np.mean(w))#0.5
