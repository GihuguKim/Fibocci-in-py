# Program to print the Fibonacci series up to n terms

# Ask the user how many terms they want
n = int(input("Enter the number of terms: "))

# First two terms
a, b = 0, 1
count = 0

# Check if the number of terms is valid
if n <= 0:
    print("Please enter a positive number.")
elif n == 1:
    print("Fibonacci sequence up to", n, "term:")
    print(a)
else:
    print("Fibonacci sequence:")
    while count < n:
        print(a)
        next_term = a + b
        # Update values
        a = b
        b = next_term
        count += 1
