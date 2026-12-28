name = "Welcome to the world of programming"
spacedname = "   Welcome to the world of       programming.    "

# strings are immutable

# len 
print(len(name))

# lower method
print(name.lower())

# upper method
print(name.upper())

# title method
print(name.title())

# count method
print(name.count('m'))

# lsrip method - use to remove spaced from the string
print(spacedname.lstrip())

# strip method
print(spacedname.strip())

# replace method
print(spacedname.replace(" ", ""))

# find method
# it returns the index value of first occurance of the given string
print(name.find('Welcome'))

# cneter method
name = "username"
print(name.center(len(name) + 8, "*"))