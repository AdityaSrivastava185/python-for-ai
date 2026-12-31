'''
inheritance- inheritance is one of the fundamental concept in the oops , which allows the class(child or derived class) inherits/contains the methods and attributes of another class(parent/base class)

'''

class Animal:
    def __init__(self, name):
        self.name = name
    
    def info(self):
        print(f"the name of the animal- {self.name}")

class Dog(Animal):
    def sound(self):
        print(self.name, "barks")


# Animal is the parent class and Dog is the child class
dog = Dog("tommy")
# inherited method
dog.info() # the info method is called by the parent class
dog.sound() # the sound method is called by child class

# super function

# Parent class- Animal
class Animal:
    def __init__(self, name):
        self.name = name
    def info(self):
        print(f"Animal name- {self.name}")

# child class- Dog
class Dog(Animal):
    def __init__(self, name, breed):
        # calls constructor based on MRO (Method Resolution Order)
        super().__init__(name)
        self.breed = breed
    def details(self):
        print(f"{self.name} is a {self.breed}")
dog = Dog("tommy", "golden retriever")
dog.info()
dog.details()

# method overriding in inheritance
# method overriding allows the child class to have own implmentation of a method that already exists in the parent class while maintaing the inheritance behaviour in the class
class Animal:
    def sound(self):
        print(f"the animal sound")
class Cat(Animal):
    def sound(self):
        print("meoww")

cat1 = Cat()
cat1.sound()