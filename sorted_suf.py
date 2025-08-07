n = int(input())
a = list(map(int, input().split()))

max_len = 1
cur_len = 1

for i in range(n - 2, -1, -1):
    if a[i] >= a[i + 1]:
        cur_len += 1
    else:
        break
max_len = max(max_len, cur_len)

cur_len = 1

for i in range(n - 2, -1, -1):
    if a[i] <= a[i + 1]:
        cur_len += 1
    else:
        break
max_len = max(max_len, cur_len)

print(max_len)
