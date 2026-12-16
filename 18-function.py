# functions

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