# 动态绑定属性和方法
class Student(object):
    pass

s = Student()
s.name = 'Michael'
print(s.name)

def set_age(self, age):
    self.age = age

from types import MethodType
s.set_age = MethodType(set_age, s)
s.set_age(25)
print(s.age)           

s2 = Student()
print(hasattr(s2, 'set_age'))

#给类绑定方法
def set_score(self, score):
    self.score = score

Student.set_score = set_score
s2 = Student()
s2.set_score(99)
print(s2.score)

#__slots__
class Student(object):
    __slots__ = ('name', 'age')

s = Student()
s.name = 'Michael'
s.age = 25
print(s.name, s.age)

s.score = 99          

#继承
class GraduateStudent(Student):
    pass

g = GraduateStudent()
g.score = 9999
print(g.score)

class GraduateStudent2(Student):
    __slots__ = ('score',)

g2 = GraduateStudent2()
g2.name = 'A'
g2.age = 20
g2.score = 99 
print(g2.name, g2.age, g2.score)