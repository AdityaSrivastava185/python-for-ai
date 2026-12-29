
f = open("01-helloworld.py", 'r')
print(f"file - {f}")

# reading the file
text = f.read()
print(f"content - {text}")

# closing the file
file = open("01-helloworld.py", "r")
# Perform file operations
file.close()

# writing the file
# instead of manually opening and closing file , we can use with statement for file handling with automatically handles the opening and closing of file
with open("try.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("File handling is easy with Python.")

print("File written successfully")

# handling exception with file handling
try:
    with open("try.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError as e:
    print("Error:", e)

print("file has been read")

# reading the file line by line
file = open("try.txt", 'r')
for line in file:
    print(line.strip()) # strip method removes the new line characters
file.close()

# using readline() method

file = open("try.txt", 'r')
print(file)
line = file.readline()
while line:
    print(line)
    line = file.readline()
file.close()
