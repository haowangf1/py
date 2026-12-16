import torch


"""
PyTorch
│
├── torch                       核心 Python 包
│   │
│   ├── Tensor                  张量类
│   ├── tensor()                创建张量的函数
│   ├── matmul()                矩阵乘法函数
│   ├── zeros()                 创建全零张量的函数
│   │
│   ├── autograd                自动求导模块
│   ├── nn                      神经网络模块
│   ├── optim                   优化器模块
│   ├── cuda                    GPU 支持模块
│   └── utils.data              数据加载模块
│
├── torchvision                 计算机视觉扩展包
│
└── torchaudio                  音频处理扩展包
"""



print(torch.__version__)#2.11.0+cu128
"""
cu128指
CUDA 12.8 版本
CUDA 是 NVIDIA 开发的 GPU 并行计算平台，允许程序使用显卡进行通用数学计算，而不仅仅是图形渲染。
"""




"""
常用接口

一、张量创建

torch.tensor(data, dtype=None, requires_grad=False)
    创建张量
    data：输入数据
    dtype：数据类型，如 torch.float32
    requires_grad：是否跟踪梯度

torch.normal(mean, std, size, requires_grad=False)
    创建正态分布随机张量
    mean：均值
    std：标准差
    size：张量形状，如 (200, 784)

torch.zeros(size)
    创建全零张量
    size：张量形状


二、矩阵运算

x.shape                 获取张量形状
x.ndim                  获取张量维数
x.T                     二维矩阵转置
x.reshape(m, n)         调整为 m 行 n 列
x.unsqueeze(dim)        在指定位置增加一个维度
x.squeeze(dim)          移除指定的大小为 1 的维度

a @ b                   矩阵乘法
torch.matmul(a, b)      矩阵乘法
a * b                   逐元素相乘
x ** n                  逐元素幂运算
x.sum()                 所有元素求和
x.mean()                所有元素求平均值


三、激活函数

torch.sigmoid(x)        Sigmoid 激活函数
torch.relu(x)           ReLU 激活函数
torch.tanh(x)           Tanh 激活函数
torch.softmax(x, dim)   沿指定维度执行 Softmax


四、损失函数

torch.nn.MSELoss(reduction='mean')
    均方误差损失函数
    reduction='mean'：平方误差求平均
    reduction='sum' ：平方误差求和
    reduction='none'：保留各元素平方误差

loss_function(output, target)
    output：预测值
    target：目标值


五、自动求导

x.requires_grad         是否跟踪梯度
x.is_leaf               是否为叶子张量
x.grad_fn               获取反向求导节点
x.grad                  获取梯度
x.backward()            执行反向传播
x.retain_grad()         保留非叶子张量梯度
x.grad.zero_()          将已有梯度清零
x.detach()              脱离计算图
torch.no_grad()         临时关闭梯度跟踪


六、优化器

torch.optim.SGD(params, lr, momentum=0)
    随机梯度下降优化器
    params：待更新的参数集合
    lr：学习率
    momentum：动量

optimizer.zero_grad()   清除历史梯度
optimizer.step()        根据梯度更新权重


七、神经网络封装

torch.nn.Module         神经网络模型基类

torch.nn.Parameter(data, requires_grad=True)
    创建可注册的模型参数
    data：初始张量

torch.nn.Linear(in_features, out_features, bias=True)
    创建全连接层
    in_features：输入节点数量
    out_features：输出节点数量
    bias：是否使用偏置

model.forward(x)        定义前向传播逻辑
model(x)                调用模型执行前向传播
model.parameters()      获取模型参数
model.train()           切换训练模式
model.eval()            切换评估模式


八、其他常用接口

x.item()                单元素张量转 Python 数值
x.numpy()               CPU 张量转 NumPy 数组（需脱离梯度跟踪）
x.argmax(dim)           获取指定维度最大值的索引
x.to(device)            迁移到指定设备
x.float()               转换为 float32
torch.cuda.is_available()  判断 GPU 是否可用

"""




