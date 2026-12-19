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

l1 = [10, "A", 30]
l2 = ["A", "B"]
for i in l1:
    if i in l2:
        print(i," is found in l2")
    else:
        print(i, " Not found in l2")


# slicing in list

l1 = [21, 45, 67, 89, 90, 54, 34]
print(l1[0:5])
print(l1[:7])
print(l1[4:])
print(l1[::2])
print(l1[::-1])
print(l1[::])
print(l1[5:1])
print(l1[4::])

# built in functions in list

l1 = [12, 20, 30, 40, 50]
print("length", len(l1))
l1.append(60)
print("List after appending 60 - ", l1)
l1.append([70, 80])
print("List after appending 70 and 80 - ", l1)
x = ("Hello", 2,3)
l2 = list(x)
print("converting the collection into list - ", list(x))
print(l1.index(40))
print(l2.index('Hello'))
l1[0] = 100
print("List - ", l1)
l1.insert(1,15)
print("List after inserting value 15 at index number 1 - ", l1)
print("reversing the list - ", l1.reverse())

# append and extend function

l3 = [10,20]
l3.append(30)
l3.append([40, 50])
l3.extend([70, 80, 90])
print("list after appending - ", l3)
print("list after appending multiple elements - ", l3)
print("list after extending multiple items - ", l3)

# pop, remove and clear function 

l4 = [10, 20, 30, 40, 50, 30, 60, 70, 80]
l4.remove(40)
l4.pop()
# l4.clear()
print("list after removing 40 - ", l4)
print("list after pop - ", l4)
# print("list after clear - ", l4)
l4.sort()
print("list after sorting - ", l4)
l4.reverse()
print("list after reverse - ", l4)
l5 = l4.copy
print("Copied list - ", l5)

# min, max and count funtion

print(min(l4))
print(max(l4))
print(l4.count(30))

#  del statement
# del statement deletes the specified list of elements , slice them and complete list

del l4[0]
print(l4)
del l4[2:5]
print(l4)
del l4
print(l4)