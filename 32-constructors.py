'''
constructors - constructors are special methods that are use to initialise objects from a class
we have two constructors inside of a class that handle object creation

__new()__ - the method is used to create and return the new instance object of a class. it allocates the new memory to the object and it is called before calling the __init__()

__init()__ - the method is use to initalise the new object of the class

'''

class Cars:
    def __init__(self):
        self.name = "toyota"

car1 = Cars()
print(car1.name)

'''

self as default argument - self in the class is a parameter that represents the instance of the class itself, allowing the user to access and modify attributes and methods

it is not a keyword , the word self is generally a writing convention in python programming

the main reason to use self is to make oops in python make explicit rather than implicit by requiring the instance of the class as the first parameter


'''

class Car:
    def __init__(self, name, year):
        self.name = name
        self.year = year
    def display(self):
        print(f"The name of the class is Car")
        return (f"The name of the car is {self.name} and the year is {self.year}")

# create the instance of car class
car3 = Car("toyota", 2020)
car4 = Car("honda", 2021)

print(car3.name)
print(car3.year)
print(car3.display())
print(car4.display())

# circle class for area calculation

class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return (f"the area of circle of given radius - {self.radius} is {(3.14)*(self.radius**2)}")

# creating the instance variable of class circle
area1 = Circle(5)
print(area1.area())