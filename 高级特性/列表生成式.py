print('help')

l = [x*x for x in range(100) if x%25==0]
print(l)


# os.listdir可以列出文件和目录
#[d for d in os.listdir('.')] 