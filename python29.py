"""Calculate basic statistics for a list of integers."""

numbers_text = input("Enter integers separated by spaces: ")
numbers = [int(value) for value in numbers_text.split()]

if not numbers:
    print("Please enter at least one integer.")
else:
    print(f"Count: {len(numbers)}")
    print(f"Minimum: {min(numbers)}")
    print(f"Maximum: {max(numbers)}")
    print(f"Average: {sum(numbers) / len(numbers):g}")
