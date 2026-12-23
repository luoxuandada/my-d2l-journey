**今天学习的知识** 
- 安装第三方模块
1. 使用包管理工具pip安装第三方模块
2. 第三方库都会在Python官方的pypi.python.org网站注册
3. 使用方法:pip install + 模块名字
4. 默认情况下，Python解释器会搜索当前目录、所有已安装的内置模块和第三方模块，搜索路径存放在`sys`模块的`path`变量中
要想改成自己的搜索目录有两种方法:1. 直接修改`sys.path`:sys.path.append('路径') 2. 设置环境变量`PYTHONPATH`
5. PIL 是模块名，Pillow 是包名，装 pillow、导入 PIL
6. `sys.path` 是模块搜索路径列表，site-packages 在里面，PIL 就住那儿
6. import 只按 sys.path 找，不是“电脑上有就能用”

**疑难点**
1. 为什么用 `python -m pip` 不用直接 `pip`？
答案：保证装进当前这个 python 的 site-packages，避免装到另一个环境。
2. PIL 和 Pillow 什么关系？
答案：包名 Pillow，导入名 PIL，同一个库。
3. sys.path 是什么？
答案：import 时按顺序查找模块的目录列表，包含当前目录、标准库、site-packages。
4. PATH 和 PYTHONPATH 有什么区别？
答案：PATH 给系统找命令（python/git），PYTHONPATH 给 Python 找模块。
5. import 是电脑上有就能用吗？
答案：不是，模块必须在 sys.path 的某个目录里，且是当前解释器装的。

**今日感想**
今天学习了安装第三方模块，我的感悟是终于可以让python变得更丰富了，比如今天粗略接触了一下Pillow模块，终于知道生成图片是怎么用Python写出来的了。这节还是偏理论，不过有助于对后面去学习常用板块的理解。