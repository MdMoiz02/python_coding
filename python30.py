"""Print the first n numbers in the Fibonacci sequence."""

count = int(input("How many Fibonacci numbers should be printed? "))

if count < 0:
    print("Please enter a non-negative number.")
else:
    first, second = 0, 1
    for _ in range(count):
        print(first, end=" ")
        first, second = second, first + second
    print()
