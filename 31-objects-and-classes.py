''' class - a class is the user defined template for creating objects, it contians a set of data and functions that makes it easier to use and manage. a class is used to defined multiple instances of objects

for example - class(human) , a human can be a class and the objects can be multiple persons

a class can be defined using the keyword called class, followed by the class name and : , classes also contains attributes inside of them

attributes - the attributes are the variables defined in the class and represent the properties of the function

'''

# defining the clas
class Dog:
    sound = 'bark'  # sound is the attribute

'''

objects - an object is the specific instance of the class, it contains it's own set of data(isntance variables) and can invoke methods defined in it's class. multiple objects can be created using the same class with their own set of unique attributes

'''

# create and object class called Dog

class Dog:
    sound = "Bark"

# create the object from the class
# syntax = variable_name = class()

dog1 = Dog()
print(dog1.sound) # sound attribute is the class attribute , so it can be directly access through all the objects of it's class by dog1

# Initiate Object with __init__() - __init__() is a methods that act as a contructor inside of it's class, that executes when an object is created, it is used to initilise the object with the values provided at the time of object creation

class Dog:
    # shared class attribute
    species = "canine"

    def __init__(self, name , age):
        #object's instance attribute
        # self refers to the current object and is used to create data inside it
        self.name = name 
        self.age = age

# creating an object with the dog class
dog2 = Dog('tommy', 12)
print(dog2.name)
print(dog2.age)
print(dog2.species)

# __str__() Method - __str__() is used to define custom string representation of an object

class Dog:
    species = "canine"

    def __init__(self, name , age):
        self.name = name
        self.age = age

    # the self method takes the (self) parameter to access the instance's attributes
    def __str__(self):
        return f"The {self.name} belongs to the class DOG and is {self.age} years old"

dog3 = Dog('tommy', 12)
print(dog3)