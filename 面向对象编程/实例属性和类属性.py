"""
从 C++ 理解：self.name 类似普通成员变量，类中直接写的 school 类似 static 成员变量。
"""

class student:
    school =  'jinhong'
    def __init__(self,name):
        self.name = name

s = student('wanghao')
print(s.name,s.school)

s2 = student('chenyansong')
print(s2.name,s2.school)