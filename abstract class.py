from abc import ABC,abstractmethod
class absclass(ABC):
    def print(self,x):
        print("passed value: ",x)
    @abstractmethod
    def task(self):
        print("we are inside absclass task")
class test(absclass):
    def task(self):
        print("we are inside test task")
testobj=test()
testobj.task()
testobj.print(100)