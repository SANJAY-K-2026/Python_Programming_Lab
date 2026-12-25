limit = int(input("Enter the range(upper limit): "))
even_count = 0
odd_count = 0
for num in range(1,limit+1):
    if num%2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1
print("No of even numbers from 1 to",limit,"=",even_count)
print("No of odd numbers from 1 to",limit,"=",odd_count)
