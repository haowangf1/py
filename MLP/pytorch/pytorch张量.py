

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
y = x+3
print(y)

print(y.grad_fn)
print(y.grad_fn.next_functions)
