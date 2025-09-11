from abc import ABC, abstractmethod
class Stud(ABC):
   @abstractmethod
 def Details(self):
      pass
class Child(Stud):
def Details(self):
         print("Im abstract method")
c = Child()
c.Details()
