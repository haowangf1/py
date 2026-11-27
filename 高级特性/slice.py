
#list 切片
nums = list(range((100)))
print(nums)
print(nums[0:3])#不包括3
print(nums[-10:-1])#不包含-1
print(nums[-10:])
print(nums[-1])

#tuple切片
numstuple = (1,2,3)
print(numstuple[0:2])#tuple也是一种list，唯一区别是tuple不可变。因此，tuple也可以用切片操作，只是操作的结果仍是tuple：
