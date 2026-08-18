a = 10
b = 20
temp = a
a = b
b = temp
print(f"After swap (Method 1): a = {a}, b = {b}")
x = 5
y = 15
x, y = y, x
print(f"After swap (Method 2): x = {x}, y = {y}")
p = 30

q = 40

print(f"Before swap (Method 3): p = {p}, q = {q}")

p = p + q
q = p - q
p = p - q

print(f"After swap (Method 3): p = {p}, q = {q}")
