def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

num = int(input("Enter a number: "))
print("Factorial of", num, "=", factorial_iterative(num))
