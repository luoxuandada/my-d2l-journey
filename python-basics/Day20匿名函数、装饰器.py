#书内练习 请用匿名函数改造代码：
L = list(filter(lambda n:n % 2 == 1 , range(1, 20)))
print(L)

#decorator写法
def log(func):
    def wrapper(*args, **kw):
        print('call %s():' % func.__name__)
        return func(*args, **kw)
    return wrapper

#decorator模板
def outer(func):
    def x():
        # 在执行原函数前触发
        func()
        # 在执行原函数后触发
    return x

#书内练习
import time, functools
def metric(fn):
    def wrapper(*args, **kw):
        print('begin call')
        result = fn(*args, **kw) 
        print('end call')
        return result
    return wrapper
# 测试
@metric
def fast(x, y):
    time.sleep(0.0012)
    return x + y;
@metric
def slow(x, y, z):
    time.sleep(0.1234)
    return x * y * z;
f = fast(11, 22)
s = slow(11, 22, 33)
if f != 33:
    print('测试失败!')
elif s != 7986:
    print('测试失败!')
else:
    print('测试通过!')