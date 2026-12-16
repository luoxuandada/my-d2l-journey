#把这个list所有数字转为字符串
list(map(str, [1, 2, 3, 4, 5, 6, 7, 8, 9]))

#str2int函数
from functools import reduce
DIGITS = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
def str2int(s):
    def fn(x, y):
        return x * 10 + y
    def char2num(s):
        return DIGITS[s]
    return reduce(fn, map(char2num, s))

#书内练习
#利用map()函数，把用户输入的不规范的英文名字，变为首字母大写，其他小写的规范名字。输入：['adam', 'LISA', 'barT'] ，输出：['Adam', 'Lisa', 'Bart'] ：
def normalize(name):
    return name[0].upper() + name[1:].lower()
# 测试:
L1 = ['adam', 'LISA', 'barT']
L2 = list(map(normalize, L1))
print(L2)

#Python提供的sum() 函数可以接受一个list并求和，请编写一个prod() 函数，可以接受一个list并利用reduce() 求积：
from functools import reduce
def prod(L):
    def mul(x, y):
        return x * y
    return reduce(mul, L)
# 测试:
print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')

#利用map 和reduce 编写一个prod() 函数，可以接受一个str2float 函数，把字符串'123.456' 转换成浮点数123.456 ：
from functools import reduce
def str2float(s):
    Parts = s.split('.')
    def fn(x, y):
        return x * 10 + y
    I = reduce(fn, map(int, Parts[0]))
    F = reduce(fn, map(int, Parts[1]))
    return I + F / (10 ** len(Parts[1]))
#测试
print('str2float(\'123.456\') =', str2float('123.456'))
if abs(str2float('123.456') - 123.456) < 0.00001:
    print('测试成功!')
else:
    print('测试失败!')