#!/usr/bin/env python3 
# -*- coding: utf-8 -*-

#!/usr/bin/env python3 表示：在 Linux/macOS 上直接执行脚本（如 ./hello.py）时，告诉系统使用环境中的 python3 来运行。
#如果用 python hello.py 或通过 IDE 运行，通常不需要这行。


#任何模块代码的第一个字符串都被视为模块的文档注释
' a test modle'

import sys

def printargs():
    if len(sys.argv)==1: # sys模块用argv把所有参数收集为list,如果不传参，argv默认有一个参数就是当前模块名称： 名称.py
        print(f'name of modle is{sys.argv[0]}')
    if len(sys.argv)==2:
        print(f"hello {sys.argv[1]}")

if __name__ == "__main__":
    printargs()