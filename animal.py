from abc import ABC,abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("i can run and walk")
class dog(animal):
    def move(self):
        print("i can bark")
class lion(animal):
    def move(self):
        print("i can roar")
class snake(animal):
    def move(self):
        print("i can slither")
r=human()
r.move()
k=snake()
k.move()
r=dog()
r.move()
k=lion()
k.move()