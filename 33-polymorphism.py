'''
ploymorphism - polymorphism is a concept in oops which means "many form" that allows the same method to work differently depending upon the type of data it works with, this flexibilty helps in creating more flexible, reusable and maintainable code

Types of polymorphism - there are two types of polymorphism 
1. compile time polymorphism (static polymorphism) - it contains method overloading
2. Runtime polymorphism (dynamic polymorphism) - it contains method overriding
'''

# compile time polymorphism
class claculator:
    def add(self, *numbers):
        return (sum(numbers))

clac = claculator()
print(clac.add(2,5))

# run time polymorphism

''' 
in runtime polymorphism , the method sound() which is defined inside of the animal class is inherited by the class Dog() and the sound method in animal class is overridden by the dog class and child class overrides the inherited method with their own implmentation

'''
class Animal():
    def sound(self):
        print(f"Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print(f"Dog barks")

animals = [Dog(), Animal()]
for animal in animals:
    animal.sound()


'''
built-in function that follows runtime polymorphism are len() and max() that behaviour depends upon the type of objects given in the methods
'''

# ploymorphism in functions

class Pen:
    def use(self):
        return "writing"

class Eraser:
    def use(self):
        return "erase"

def PerformTask(tool):
    print(tool.use())

PerformTask(Pen())
PerformTask(Eraser())

# polymorphism in opertors - the behaviour of the task will depend upon the operaands types

print(7 + 5)
print('a' + 'a')
 