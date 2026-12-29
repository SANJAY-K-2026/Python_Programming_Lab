a = float(input("Enter the first number:"))
b = float(input("Enter the second number:"))
c = float(input("Enter the third number:"))
minimum = a
maximum = a
if b < minimum:
    minimum = b
if b > maximum:
    maximum = b
if c < minimum:
    minimum = c
if c > maximum:
    maximum = c
print("Minimum among the three numbers = ",minimum)
print("Maximum among the three numbers = ",maximum)
