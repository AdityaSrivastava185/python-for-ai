'''
abstraction- the abstraction in oops is a process of hiding implmentation details while showing only essential functionalities to make code simpler and cleaner to interact with in the form of interface

it seperates what an object can perform from how it performs the operation, and it allows to keep the common functionlaity and keeping the implmentation specific to their classes
1. Interface defines the operations available to the use
2. Implementation contains the actual logic used to perform those operations

abstraction has some types of design approaches 

1. ABC(Abstract Base Classes)- An Abstract Base Class is a class designed to define a common structure for other classes. It can contain abstract methods that subclasses must implement and regular methods that provide shared functionality.

2. Duck Typing- It's an approach in which an object's suitability is determined by its available methods and attributes rather than its class or inheritance hierarchy.

3. High-Level Functions and APIs- It provides built-in functions and APIs that hide complex internal operations behind simple interfaces. Users can perform operations without knowing how python processes the data internally.

'''

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f"Area: {self.area()}"


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rect = Rectangle(4, 5)

print(rect.area())
print(rect.describe())