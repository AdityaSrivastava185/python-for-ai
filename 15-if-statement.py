# syntax
# if statement:
    # code block - will run if the condition is true

age = 1
if age >= 18:
    print("the user can vote")


# pass statement

x = 17
if x > 10:
    pass
print("code block after pass")

# else statement
# the code inside else block runs when the condition is flase of if statement
if age > 18:
    print("The user can vote")
else:
    print("the user can not vote")


# nested if else statement

if age > 18 :
    if x > 5:
        print("the user can vote")
    else:
        print("the user can not vote")
else:
    print("ending block")

# if-elif else statement
userage = int(input("Enter the age - "))
if userage > 0 and userage < 3:
    print("free ticket for kids")
elif userage > 3 and userage < 10:
    print("fare of the ticket is 150")
elif userage > 10 and userage < 60:
    print("fare of the ticket is 200")
else:
    print("fare of the ticket is 250")


# match condition
