# while loop

i = 1
while (i <=5 ):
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

# do while loop - it runs the iteration atleast once and then the further iteration continues when the condition is true

i = 0
while True:
    print(i)
    i = i + 1
    if(i % 10 == 0):
        break