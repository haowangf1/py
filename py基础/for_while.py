names = ["", "Bob", "Alice", "Grace"]
for name in names:
    if name == "":
        print("empty name")
        continue
    print("hello", name)

nums = list(range(1, 100))


# py的 for循环没有块级作用域，sum在for循环外也可以访问 ,还有match while都没有块级作用域，
# 但是函数def和类class有块级作用域，列表、集合、字典推导式及生成器表达式
for num in nums:
    sum = 0
    sum += num
print("sum is", sum)


somenums = list(range(101))#0-100 不包含101
somenumssum = 0
for num in somenums:
    somenumssum += num
print("list(range(101)) sum is", somenumssum)

n=10
while n>0:
    print(n)
    n -= 1