# Lambda functions are small anonymous functions, meaning they do not have a defined name. These are small, short-lived functions used to pass simple logic to another function.

a = 'welcometotheworldofprogramming'
upper = lambda x: x.upper()  
print(upper(a))

# condition check
check = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(check(5))   
print(check(-3))  
print(check(0))

# list comprehension
func = [lambda arg=x: arg * 10 for x in range(1, 5)]
for i in func:
    print(i())

# returning multiple ans
calc = lambda x, y: (x + y, x * y, x - y)
res = calc(3, 4) 
print(res)

# filter
c = [1, 2, 3, 4, 5, 6]
even = filter(lambda x: x % 2 == 0, c)
print(list(even))

# map
a = [1, 2, 3, 4]
double = map(lambda x: x * 2, a)
print(list(double))

# reduce
from functools import reduce
a = [1, 2, 3, 4]
mul = reduce(lambda x, y: x * y, a)
print(mul)

nums = [1, 2, 3]
res = list(map(lambda x: x * 2, nums))
print(res)

f = lambda: "Hello"
print(f())