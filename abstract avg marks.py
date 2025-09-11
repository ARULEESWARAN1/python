#average of class members
from abc import ABC, abstractmethod

class Student(ABC):
    @abstractmethod
    def average(self, marks):
        pass

class Child(Student):
    def average(self, marks):
        avg = sum(marks) / len(marks)
        print(f"Average Marks of Student:{avg:3f} ")
c = Child()
marks = [85, 90, 78, 92, 88]  
c.average(marks)
