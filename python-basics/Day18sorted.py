#书内练习假设我们用一组tuple表示学生名字和成绩,请用sorted() 对上述列表分别按名字排序
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]
def by_name(t):
    return t[0]
L2 = sorted(L, key=by_name)
print(L2)
#再按成绩从高到低排序：
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]
def by_score(t):
    return t[1]
L2 = sorted(L, key=by_score, reverse=True)
print(L2)

#额外练习:把 ['bob', 'Alice', 'candy'] 忽略大小写排序
N = ['bob', 'Alice', 'candy']
print(sorted(N, key=str.lower))
