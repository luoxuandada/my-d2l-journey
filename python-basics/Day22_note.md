**今天学习的知识** 
- 使用模块
1. 如何写模块（标准化模板,可写可不写）: 
第一行写#!/usr/bin/env python3 (确保文件直接在Unix/Linux/Mac上运行)
第二行写# -*- coding: utf-8 -*- (文件本身使用标准UTF-8编码)
第四行是字符串,表示模块的文档注释
第六行使用__author__ 变量把作者写进去
2. 作用域: _前缀实现指明函数和变量的使用对象
公开的（public）:正常使用,比如：`abc` ，`x123` ，`PI`等；
特殊变量:__xxx__可以直接被引用，但是有特殊用途，我们自己的变量一般不用  如`__author__` ，`__name__` 
非公开的(private):_xxx和__xxx，不应该直接被引用 如`_abc`,`__abc`

**疑难点**
1. import 后面为什么不写 .py？
答案：import 按模块名找，写 .py 会被当成“包里的 py 子模块”，报 not a package。
2. 为什么 import hello 后没有输出？
答案：import 只加载模块、执行顶层 def，不调用函数体；要 hello.test() 才打印。
3. __name__ 什么时候是 '__main__'？
答案：文件被直接运行时；被 import 时是模块名。
4. sys 是干嘛的？
答案：和 Python 解释器打交道的模块，sys.path 是模块搜索路径。
5. import 有几种写法，分别怎么用？
答案：import math → 用 math.sqrt(16)；from math import sqrt → 直接用 sqrt(16)；
import math as m → 用 m.sqrt(16)。区别是后面要不要写模块名前缀。

**今日感想**
使用模块这部分，一开始不太理解if __name__ == '__main__' 其实意思很简单，就是说只有直接运行的时候才会执行，import调用的时候只加载模块、执行顶层 def，不调用函数体。公开的变量名一般都写在外部，私有的变量名一般都写在内部。