**今天学习的知识**
- 获取对象信息
1. type() 获取对象类型 返回对应的Class类型
2. type() 只返回这个对象自己“最原始”的那个类型，不会往上找父类
3. isinstance() 可以判断子类以及父类以上
4. isinstance() 可以判断一个变量是否是某些类型中的一种
5. dir() 获得一个对象的所有属性和方法
6. 类似``__xxx__`` 的属性和方法在Python中都是有特殊用途的，比如``__len__ ``方法返回长度。
7. ``getattr()`` /`` setattr()`` / ``hasattr()``：读属性、设属性、查属性
8. getattr(obj, 'z', 404)` 不存在返回默认值 404，不带默认值报 AttributeError

**疑难点**
1. `type(h)` 为什么是 Husky 而不是 Animal？
答案：type 只查对象本身的类型，沿继承链找的是 isinstance。
2. `isinstance(h, Dog)` 为什么 True？
答案：Husky 继承 Dog，Husky 的实例也是 Dog 类型。
3. `getattr(obj, 'z')` 和 `getattr(obj, 'z', 404)` 区别？
答案：不带默认值抛 AttributeError，带了就返回 404。
4. `fn = getattr(obj, 'power'); fn()` 为什么得到 81？
答案：getattr 取到方法本身，加括号执行 power()，`self.x * self.x = 81`。
5. `dir('ABC')` 里为什么有 `__len__`？
答案：`len()` 内部就是调用对象的 `__len__()`。

**今日感想**
今天学习了获取对象信息，新学有type()、dir()、getattr()、 setattr()、hasattr()这几个函数，type主要是查询对象类型的，dir主要是获取对象的方法，getattr主要是读属性，确认某个对象是否有特定的属性，setattr给某个对象添加特定的属性，hasattr检查对象属性是否存在。