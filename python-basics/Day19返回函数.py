#函数可以返回值
def lazy_sum(*args):
    def calc():
        total = 0
        for n in args:
            total += n
        return total
    return calc

f = lazy_sum(1, 2, 3)
print(f)
print(f())

#书内练习:用闭包返回一个计数器函数，每次调用它返回递增整数：
def createCounter():
    x = 0
    def counter():
        nonlocal x
        x = x + 1
        return x
    return counter
# 测试:
counterA = createCounter()
print(counterA(), counterA(), counterA(), counterA(), counterA()) # 1 2 3 4 
5
counterB = createCounter()
if [counterB(), counterB(), counterB(), counterB()] == [1, 2, 3, 4]:
    print('测试通过!')
else:
    print('测试失败!')