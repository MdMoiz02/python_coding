"""Calculate the GCD and LCM of two positive integers."""

import math

first = int(input("Enter the first positive integer: "))
second = int(input("Enter the second positive integer: "))

if first <= 0 or second <= 0:
    print("Please enter positive integers.")
else:
    gcd = math.gcd(first, second)
    lcm = abs(first * second) // gcd
    print(f"GCD: {gcd}")
    print(f"LCM: {lcm}")
