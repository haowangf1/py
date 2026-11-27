a = "abc"
b = a
a = "xyz"
print("b:" ,b)
b = a
print("b:" ,b)
#这里 b =a 是赋值不是引用 所以 b=a  但是 b此后不随a自动变化