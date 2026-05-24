# Taking two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Displaying methods
print("\nChoose swapping method")
print("1. Using third variable")
print("2. Using arithmetic")
print("3. Using tuple swapping")

# Taking user choice
choice = int(input("Enter your choice: "))

# Method 1
if choice == 1:
    temp = a
    a = b
    b = temp
    print("Swapping using third variable")

# Method 2
elif choice == 2:
    a = a + b
    b = a - b
    a = a - b
    print("Swapping using arithmetic")

# Method 3
elif choice == 3:
    a, b = b, a
    print("Swapping using tuple swapping")

# Invalid choice
else:
    print("Invalid choice")

# Final output
print("After swapping:")
print("a =", a)
print("b =", b)