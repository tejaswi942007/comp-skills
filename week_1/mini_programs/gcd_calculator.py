from math import gcd
print("welcome to the gcd calculator. we'll do for you what you learned to do in 3rd grade but immediately forgot on the 4th grade standardized test")
print("what two numbers would you like to find the greatest common divisor for?")

num1 = int(input("number 1: "))
num2 = int(input("number 2: "))

print("The greatest common divisor of " + str(num1) + " and " + str(num2) + " is " + str(gcd(num1, num2)))
