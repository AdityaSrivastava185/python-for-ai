# Tuples - tuples are ordered collection of data items, and they are immutable in nature, which signifies that the elements inside of tuple can not be updated or modified once declared. they are seperated by comman inside () brackets

tup = (1,)
tup2 = (1,2,3,4)
tup3 = ("blue", "green", "orange")
tup4 = (2, "blue", 3.2, True)
print(tup)
print(tup2)
print(tup3)
print(tup4)

# indexing in tuples
print(tup4[0])
print(tup4[-1])

# operation in tuple

if 342 in tup4:
    print("The value is present")
else:
    print("The value is not present in the tuple")

tup5 = tup4
print("Tuple 5- ", tup5)
print("Tuple4 id- ", id(tup4))
print("Tuple5 id- ", id(tup5))

# methods in tuples
# to make changes in the tuple , we need to first convert the tuple to list and then we can updates and then we can change again to tuple
list1 = list(tup4)
print("List- ", list1)

# function which converts the tuple into list
def tupleToList(tuple):
    # docstring
    '''The function takes an tuple as a parameter and convert the tuple into a list and return the list'''
    return list(tuple)
list2 = tupleToList(tup2)
print("List2- ", list2)

print(tup4.count(2))
print(tup4.index(2))
print(len(tup4))
# printing docstring
print(tupleToList.__doc__)