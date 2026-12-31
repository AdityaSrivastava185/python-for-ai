'''
encapsulation- the idea of encapsulation is to bind the data members and methods into a single unit, and it improves maintainability, readability, and usability. it keep data and properties together in class while controlling how the data can be accessed outside the class

'''

class Person:
    def __init__(self, name, age):
        self.name = name
        # private property
        # the age property can not be accessed directly outside the class but can be accesses inside of teh init() for implmentation
        self.__age = age

person1 = Person("aman", 12)
print(person1.name)

'''
types of access modifiers- 
1. public - public members are variables or methods accessible from anywhere, including inside and outside the class.

2. private- private members are variables or methods intended to restrict direct access from outside the class.

3. protected- protected members are variables or methods intended for use within a class and its subclasses
'''

# public member class example
class Animal:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print(f"Animal name- {self.name}")
        print(f"Animal breed- {self.breed}")
dog1 = Animal("tommy", "golden retriever")
dog1.display()

# protected memeber class example

class Employee:
    def __init__(self, name , age):
        self.name = name
        # protected property (_age)
        self._age = age

class SubEmployee(Employee):
    def show_age(self):
        print(f"Age- {self._age}")

emp1 = SubEmployee("aman", 14)
print(f"Name- {emp1.name}")
emp1.show_age()

# private member class example

class Employee:
    def __init__(self, name, age, salary):

        self.name = name  

        self._age = age

        self.__salary = salary    

    def show_salary(self):
        print("Salary:", self.__salary)

emp = Employee("Robert", 12, 60000)

print(emp.name)  

emp.show_salary()

# declaring private and protected methods
class BankAccount:
    def __init__(self):
        self.balance = 1000

    def _show_balance(self):

        print(f"Balance: ₹{self.balance}")  

    def __update_balance(self, amount):

        self.balance += amount             

    def deposit(self, amount):
        if amount > 0:

            self.__update_balance(amount)  

            self._show_balance()           
        else:
            print("Invalid deposit amount!")
            
account = BankAccount()

account._show_balance()  

account.deposit(500)

# getter and setter methods
'''
getter and setter methods are used to access and modify private attributes safely. Instead of accessing private data directly, these methods provide controlled access, allowing you to:
1. Read data using a getter method.
2. Update data using a setter method with optional validation or restrictions.
'''

class Employee:
    def __init__(self):

        self.__salary = 50000  


    def get_salary(self):    
        return self.__salary


    def set_salary(self, amount):   
        if amount > 0:
            self.__salary = amount
        else:
            print("Invalid salary amount!")

emp = Employee()

print(emp.get_salary())  

emp.set_salary(60000)   
print(emp.get_salary())