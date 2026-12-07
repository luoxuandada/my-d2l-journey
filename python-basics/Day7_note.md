**今天学习的知识**
- 函数
1. 用圆的面积来引例 引出内置函数 如圆的面积s = area_of_circle(x)
2. 抽象:如求数列的和∑
- 调用函数
1. 去官网查函数 http://docs.python.org/3/library/functions.html#abs
2. abs()函数 绝对值， max()函数 求最大值
3. 数据类型转换 int()转换为整数 float()转换为浮点数 str()转换为字符串 bool()转换为布尔值
4. 可以把函数名赋予给一个变量
5. 拓展:round(x, n) 四舍五入 round(3.14159, 2) → 3.14.
sorted(列表) 排序返回新列表 sorted([3,1,2]) → [1,2,3].
type(x) 看类型 type(3) → int
isinstance(x, int) 判断类型 isinstance(3.5, int) → False
divmod(a, b) 商和余数 divmod(17, 5) → (3, 2)
pow(a, b) 幂 pow(2, 10) → 1024

**疑难点**
1. `print(max(a)), print(min(a))` 这样用逗号连起来有什么问题？
答案：能跑，但逗号会把几个 print 的返回值（都是 None）组成一个 tuple，属于歪打正着；应该一行一个 print，报错时好定位。
2. `time = {divmod(100, 60)}` 为什么错？
答案：花括号 {} 造的是 set，不是 tuple；divmod 返回的 (3, 2) 被塞进集合，后面 `time[0]` 会报"set 不可下标"。应写 `time = divmod(100, 60)`。如果想要用两个不同的变量就这样h, m = divmod(100, 60)
3. f-string 里写 `time[0]+"小时"` 为什么不会计算？
答案：f-string 只有 `{}` 里面的内容才当代码执行，`{}` 外面原样输出文字。应写 `f"时间是{h}小时{m}分钟"`。
4. 为什么不能拿 `time` 当变量名？
答案：`time` 是标准库模块名，拿来当变量会覆盖它；用 `h`、`m`、`minutes` 这类名字。

**今日感想**
今天学习的内容相对来说没有那么多,所以自己给自己拓展了一下,今天学习的函数和调用函数主要是用来帮助我们解决有关于编程中的数学问题,明天就学习如何定义函数(造函数)了。