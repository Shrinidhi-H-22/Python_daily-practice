a = b = float('-inf')

for n in [10, 20, 5, 8, 20]:
    if n > a:
        a, b = n, a
    elif a > n > b:
        b = n

print(b)