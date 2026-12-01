inp = input()
numbers = inp.split()
x = float(numbers[0])
mn_v = float(numbers[1])
mx_v = float(numbers[2])
ans = float(x-mn_v)/(mx_v - mn_v)
print(f"{ans:.2f}")

