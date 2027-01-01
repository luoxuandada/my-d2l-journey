#书上的主层次
class Animal(object):
    pass

class Mammal(Animal):
    pass

class Bird(Animal):
    pass

class Dog(Mammal):
    pass

class Bat(Mammal):
    pass

class Parrot(Bird):
    pass

class Ostrich(Bird):
    pass

#功能类与多重继承
class Runnable(object):
    def run(self):
        print('Running...')

class Flyable(object):
    def fly(self):
        print('Flying...')

class Dog(Mammal, Runnable):
    pass

class Bat(Mammal, Flyable):
    pass

d = Dog()
d.run()
b = Bat()
b.fly()

#改写为 MixIn 命名
class RunnableMixIn(object):
    def run(self):
        print('Running...')

class FlyableMixIn(object):
    def fly(self):
        print('Flying...')

class CarnivorousMixIn(object):
    def eat(self):
        print('Eating meat...')

class Dog(Mammal, RunnableMixIn, CarnivorousMixIn):
    pass

d = Dog()
d.run()
d.eat()
print(isinstance(d, Mammal), isinstance(d, RunnableMixIn))