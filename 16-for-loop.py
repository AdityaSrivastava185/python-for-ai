# for loop

for i in range(10):
    print("Hello World", i)

for i in range(1,11):
    print("the count is", i)

# find the sum of n natural numbers

# n = int(input("Enter the number - "))
# total = 0
# for i in range(1, n+1):
#     total = total + i
# print("The sum of number is - ", total)

# break and continue
# break terminates the loop and continue skips the iteration for specific true condition and move on for the next process of iteration
for i in range(1, 6):
    if(i == 3):
        break
    print(i)

for i in range(1, 6):
    if(i == 3):
        continue
    print(i)

# step in range function

for i in range(1,21,2):
    print(i)

#  loop in string

name = "hello"
for i in name:
    print(i)