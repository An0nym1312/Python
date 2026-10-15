a = float(input("a eingeben: "))
b = float(input("b eingeben: "))

start = int(input("Start eingeben: "))
ende = int(input("Ende eingeben: "))

print()
print("x -> y")

for x in range(start, ende + 1):
    y = a * x + b
    print(x, "->", y)