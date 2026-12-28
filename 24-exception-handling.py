try:
    a = int(input("Enter the number- "))

    for i in range(1, 2):
        print(f"{a} * {i} = {a * i}")

except ValueError:
    print("Expected int value, but invalid input found")

finally:
    print("End of program")

# custom errors
b = int(input("Enter the number- "))
if(b<5):
    raise ValueError("Value should not be less than 5")
else:
    print(b)

