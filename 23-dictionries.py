# dictionaries - dictionaries in python are ordered set of key value pairs, with the following syntax - {key: value} and they are mutable which means the values can be updated and modified in python

dict1 = {
    "name": "aman",
    "age": 12
}
print(dict1)

# accessing elements in dictionary
print(dict1['name'])
print(dict1['age'])
# if the key does not exist in dictionary, .get() will return value none , instead of throwing an error
print(dict1.get('name'))
print(dict1.keys())
print(dict1.values())

print(dict1.items())
for value in dict1:
    print(f"{value} - {dict1[value]}")

print()

# methods in dictionary
# udpate

dict2 = {
    'id': 1,
    'fullname': "soham",
    'age': 12
}
dict3 = {
    'empno': 3
}

dict2.update(dict3)
print("dict2 - ",dict2)
print("dict3 - ",dict3)
# dict3.clear()
# print("dict3 - ",dict3)
dict2.pop('empno')
print("dict2 - ",dict2)
# delete the complete dictionary
del dict3