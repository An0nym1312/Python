import math
a = int(input("Enter the length of side a "))
b = int(input("Enter the length of side b: "))
c = math.hypot(a, b)
print(f"The length of the hypotenuse is: {round(c)}")