
# Program 2: Python Complex Data Type

# Declaring complex numbers
num1 = 10 + 5j
num2 = 4 + 3j

# Display complex numbers
print("First Complex Number:", num1)
print("Second Complex Number:", num2)

# Display data type
print("\nData Type:", type(num1))

# Extract real and imaginary parts
print("\nReal Part:", num1.real)
print("Imaginary Part:", num1.imag)

# Arithmetic operations
print("\n--- Arithmetic Operations ---")

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)

# Conjugate of a complex number
print("\nConjugate:", num1.conjugate())

# Absolute value (Magnitude)
print("Magnitude:", abs(num1))

# User input
print("\n--- User Input ---")

real = float(input("Enter real part: "))
imaginary = float(input("Enter imaginary part: "))

num3 = complex(real, imaginary)

print("Your Complex Number:", num3)
print("Real Part:", num3.real)
print("Imaginary Part:", num3.imag)
print("Magnitude:", abs(num3))
