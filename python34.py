"""Reverse the digits of an integer."""

number = int(input("Enter an integer: "))

sign = -1 if number < 0 else 1
digits = str(abs(number))
reversed_number = sign * int(digits[::-1])

print(f"Reversed integer: {reversed_number}")
