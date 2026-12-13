#练习 请修改列表生成式,通过添加if语句保证列表生成式能正确地执行：
L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [x.lower() for x in L1 if isinstance(x, str)]
# 测试:
print(L2)
if L2 == ['hello', 'world', 'apple']:
    print('测试通过!')
else:
    print('测试失败!')

#额外练习1 用一行生成 [1, 4, 9, 16, ..., 100]（1 到 10 的平方）。
print([x * x for x in range(1, 11)])

#额外练习2 生成 1 到 10 里偶数的平方。
print([x * x for x in range(1, 11) if x % 2 == 0])
