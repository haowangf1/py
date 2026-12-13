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




