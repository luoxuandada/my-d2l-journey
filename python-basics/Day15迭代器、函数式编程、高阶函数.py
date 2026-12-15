#一个最简单的高阶函数：
def add(x, y, f):
    return f(x) + f(y)

#拓展练习1 不用 for，用 iter + next + try/except 遍历 [10, 20, 30]，打印完三个数后捕获 StopIteration 并结束。
nums = iter([10, 20, 30])
while True:
    try:
        x = next(nums)
        print(x)
    except StopIteration:
        print("结束")
        break

#拓展练习2 手写 for 遍历字典
d = {'a': 1, 'b': 2, 'c': 3}

it = iter(d)
while True:
    try:
        k = next(it)
        print(k)
    except StopIteration:
        break