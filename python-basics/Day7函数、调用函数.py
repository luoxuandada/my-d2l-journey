a = abs # 变量a指向abs函数
print(a(-1)) # 所以也可以通过a调用abs函数
#书内练习:请利用Python内置的 hex() 函数把一个整数转换成十六进制表示的字符串：
n1 = 255
n2 = 1000
print(hex(n1))
print(hex(n2))
#拓展练习
# 用内置函数完成，不许自己写循环：
# 给 [78, 92, 65, 88, 95] 求最高分、最低分、总分、平均分（平均分保留 1 位小数）。
# 把字符串 "3.14" 转成数字，乘 2，再转回字符串。
# 用 divmod 把 100 分钟换成“1 小时 40 分钟”并打印。
# 用 isinstance 写三行判断：3、3.0、"3" 各是什么类型。
#练习1
a = [78, 92, 65, 88, 95]
print(max(a))
print(min(a))
print(sum(a))
print(round(sum(a) / len(a), 1))
#练习2
s = "3.14"
result = str(float(s) * 2)
print(result)
#练习3
h, m = divmod(100, 60)
print(f'时间是{h}小时{m}分钟')
#练习4
print(isinstance(3, int))
print(isinstance(3.0, float))
print(isinstance("3", str))