digits = list(map(int, input().split()))

if 0 in digits:
    zero_index = digits.index(0)
    digits = digits[:zero_index]

counts = [digits.count(d) for d in range(1, 10)]

total = len(digits)

sorted_digits = sorted(digits, reverse=True)

print(*counts)
print(total)
print(*sorted_digits)
