"""Check whether a non-negative integer is an Armstrong number."""

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Please enter a non-negative integer.")
else:
    digits = str(number)
    power = len(digits)
    digit_sum = sum(int(digit) ** power for digit in digits)

    if digit_sum == number:
        print(f"{number} is an Armstrong number.")
    else:
        print(f"{number} is not an Armstrong number.")
