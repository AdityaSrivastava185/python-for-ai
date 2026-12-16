# while loop

i = 1
while i <=5 :
    print("Hello world")
    i = i + 1

# sum of n numbers
total = 0
j = 1
while j <= 20:
    total = total + j
    j = j + 1
print("Total - " , total)

# find the sum of digits in number
n = input("Enter the number - ")
total = 0
i = 0
while i < len(n):
    total = total + int(n[i])
    i = i + 1
print(total)

