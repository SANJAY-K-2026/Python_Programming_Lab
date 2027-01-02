def fibonacci_iterative(n):
    a, b = 0, 1
    series = []
    for i in range(n):
        series.append(a)
        a, b = b, a + b
    return series

terms = int(input("Enter the number of terms: "))
print("Fibonacci series (iteration):", fibonacci_iterative(terms))
