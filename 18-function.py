# functions
# There are two types of function - built in function and user-defined function

def add_two(num1, num2):
    print(num1 + num2)

def add_three(num1, num2, num3):
    return num1 + num2 + num3

add_two(2,3)
ans = add_three(1,2,3)
print("ans - ", ans)

# defining a funtion that takes the string and return the last char of the string

def lastIndexChar(str):
    return str[-1]

ans = lastIndexChar("hello")
print("last index - ", ans)

# define a function to check the number is even or odd

def even_odd(num1):
    if( num1 % 2 == 0):
        return "evne"
    else:
        return "odd"
ans = even_odd(3)
print("ans - ", ans)

# function to find the largest number 
def isGreater(a, b):
    if(a > b):
        return a
    else: 
        return b
num1 = int(input("Enter the value of num1- "))
num2 = int(input("Enter the value of num2- "))
max = isGreater(num1, num2)
print("Max - ", max)

# functions inside functions

def sumAndEvenOdd(num):
    return even_odd(num)
ans = sumAndEvenOdd(3)
print(ans)


# check the string is palindrome or not

def isPalindrome(str):
    reversedWord = str[::-1]
    if(str == reversedWord):
        return True
    else:
        return False
ans = isPalindrome("madam")
print(ans)

# function arguments
# there are four types of arguments that can be provide in function- defualt arguments, keyword arguments, variable length arguments and required arguments

# defautl arguments
def average(a = 9, b = 1):
    print("The average value is- ", (a+b)/2)

average()
average(2, 4)
average(a=1)
average(b=1)

# keyword arguments - the order can be change by giving the parameter name
average(a = 1, b = 2)
average(b = 3, a = 1)

# required arguments
# here a is the required argument and b is optional
def average(a, b = 1):
    print("The average value is- ", (a+b)/2)

average(a = 1) # a = 1, b = 1
# average(b = 2) # it will throw error

# variable length argument
def average(*numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    return sum/(len(numbers))
value = average(5, 3, 4, 2)
print("value- ",value)