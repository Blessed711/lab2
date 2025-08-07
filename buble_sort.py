n = int(input())
a = list(map(int, input().split()))

count = 0
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if a[j] > a[j + 1]:  
            a[j], a[j + 1] = a[j + 1], a[j]
            count += 1
            swapped = True
    if not swapped:
        break 

print(count)
