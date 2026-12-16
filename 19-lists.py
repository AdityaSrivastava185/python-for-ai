# list in python
# List are ordered and modifiable collection of values seperated by comman under square brackets. It is mutable sequence in python, and list can also contain mixed and same type of data , and all the elementes can be accessesd using their index number

l1 = [3,43,5,3,4]
print(l1[0])
print(l1[-5])

# creating empty list
l2 = []

# updating the value at index number 0 in the list l1
l1[0] = 88
print(l1)

# appending the new element in the list 
l1.append(16)
l1.append("aman")
print(l1)

# print the memory cell number of the list l1
print(id(l1))       