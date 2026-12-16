

import torch

"""
创建普通张量
"""
x = torch.tensor(3.5)
print(x)
y =x+3
print(y)


"""
创建张量,并设置需要求导
"""
x = torch.tensor(3.5,requires_grad=True)
print(x)
y = x**2
print(y)

print(f"y.grad_fn is :{y.grad_fn}")
print(f"y.grad_fn.next_functions is: {y.grad_fn.next_functions}")
print(f"y.grad_fn._saved_self is:{y.grad_fn._saved_self}")
print(f"y.grad_fn._saved_exponent is:{y.grad_fn._saved_exponent}")
y.backward()
print(f"x grad is:{x.grad}")
print(f" x is leaf:{x.is_leaf}")
print(f" y is leaf:{y.is_leaf}")



"""
PyTorch 默认只将梯度保存到需要梯度的叶子张量 Leaf Tensor中。
Leaf Tensor 指我们显示用torch.tensor构建的张量,它不依赖其他张量,且grad_fn为NONE

1. 叶子张量(Leaf Tensor): 在 Autograd 计算图中，不由其他被跟踪的张量运算产生的张量，其 grad_fn 为 None。
2. 非叶子张量(Non-leaf Tensor): 通过被梯度跟踪的运算产生的张量，具有对应的 grad_fn 节点。
3. 梯度保存规则： PyTorch 默认只将反向传播得到的梯度累加到需要梯度的叶子张量的 .grad 属性中。非叶子张量可以通过 retain_grad() 保留梯度。

这也是神经网络所有独立初始化的可训练权重能够保存梯度并进行参数更新的原因
"""

x = torch.tensor(3.5,requires_grad=True)
w1 = torch.tensor(0.1,requires_grad=True)
w2 = torch.tensor(0.2,requires_grad=True)

h = x * w1
y = h * w2
 
loss = (y-20)**2

loss.backward() #loss对y求导是 2(y-20)而不是2y,可以理解为 a= y-20，而 loss = a**2

print(f"w1 is leaf:{w1.is_leaf}")
print(f"w2 is leaf:{w2.is_leaf}")
print(f"x is leaf:{x.is_leaf}")

print(f"w2 grad:{w2.grad}") #0.7
print(f"w1 grad:{w1.grad}")
print(f"x grad:{x.grad}")