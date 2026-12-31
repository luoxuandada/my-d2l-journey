**今天学习的知识**
- 使用 @property
1. @property 可以把方法变成属性那样调用
2. 给 getter 方法加 @property，就能用 s.score 访问，不用加括号
3. 再给同名方法加 @score.setter，就能用 s.score = 60 赋值并检查参数
4. 只定义 getter 不定义 setter，就是只读属性，强行赋值会报 AttributeError
5. 属性的方法名不要和实例变量名相同，否则会无限递归报 RecursionError
6. 使用 @property 既能让调用更简单，又能保证属性值的合法性

**疑难点**
1. `@property` 到底把什么变成了属性？
答案：把 getter 方法变成属性访问，`s.score` 自动调用 `score(self)`。
2. `@score.setter` 是什么意思？
答案：给 score 再挂一个写入口，`s.score = 60` 时调用带 value 的 score。
3. 为什么 `s.age = 30` 会报错？
答案：age 只有 getter 没有 setter，是只读属性。
4. 为什么用 `_score` 不直接用 `score`？
答案：同名会自己调自己，报 RecursionError；`_score` 是真正存值的地方。
5. Screen 的 resolution 为什么只读？
答案：它由 width 和 height 算出来，只提供 getter，不需要 setter。

**今日感想**
今天学习@property，使用完后可以把方法变成属性那样调用，属于面向对象的封装进阶教程，今天是2026年的最后一天了，从一开始学深度学习碰壁最后转到学习Python补基础知识，这一路上走了很多，也感谢自己能坚持一两个月来学习，希望明年继续努力，继续学习，新年快乐!