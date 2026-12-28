# set- set is collection of well defined objects and it contains unique elements. they are written in {} brackets , seperated by comma. they can store multiple values of multiple data type. sets are unordered collection of data elements

set1 = {1, "hello", 2.2, 5, True}
print(set1)

# to create empty set
set2 = set()
print(set2)

# accessing elements in set
for value in set1:
    print(value, end=" ")
print()

# joining sets
s1 = {1,2,3,4}
s2 = {5,6,7,8,1}
s3 = s1.union(s2)
print(s3)

# update of sets
# add all the values of s2 that are not present in s1
s1.update(s2)
print(s1)

# intersection of set
s4 = (s1.intersection(s2))
print(s4)

# add element in set
s4.add("yellow")
print(s4)