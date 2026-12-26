**今天学习的知识**
- 访问限制
1. 外部代码可以自由地修改一个实例的属性
2. 可以在属性的名字之前加上两个__变成私有变量，如self.__name = name，确保外部代码不能随意改动内部状态
3. 类似`__xxx__ `的是特殊变量，特殊变量是可以直接访问的
4. 类似`_xxx`的原则上是可以外部访问，但约定上是说，“虽然我可以被访问，但是，请把我视为私有变量，不要随意访问”。
5. 如果想要在外部代码获取参数的话，可以加`get_xxx(self)`，定义下面使用`return __xxx`
6. 如果想要在外部代码允许修改参数的话，可以加`set_xxx(self,xxx)`，定义下面使用`self.__xxx = xxx
7. Python 没有真正的 private，`_Student__score` 其实还能访问，只是不应该

**疑难点**
1. `AttributeError: no attribute 'get_gender'` 什么意思？
   答案：Student 类里没定义 get_gender 方法，或缩进跑到了类外。
2. 为什么 `bart.__score` 访问不了？
   答案：双下划线属性被 Python 改名成 `_Student__score`，外部用原名找不到。
3. 为什么类外面不能 `bart.__score`，但 `set_score` 里却能 `self.__score = score`？
   答案：双下划线只在类外部被拦，类内部可以访问；外部要改就走 get_score/set_score。
4. `set_score` 里的 raise 是干什么的？
   答案：分数不在 0–100 时主动抛 ValueError，不把非法值存进去。

**今日感想**
今天学习了访问限制，以前外部可以直接更改的参数现在通过使用`__xxx`可以阻止外部的更改，使数据更加的安全，不会因为哪次我没记住更改成别的值。但是也可以让数据访问，如get_xxx访问参数，set_xxx更改参数。