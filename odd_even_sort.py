n = int(input())
a = list(map(int, input().split()))

odd_idx = [i for i in range(n) if (i + 1) % 2 == 1]
even_idx = [i for i in range(n) if (i + 1) % 2 == 0]

odd_vals = sorted([a[i] for i in odd_idx], reverse=True)  
even_vals = sorted([a[i] for i in even_idx])             

for i, idx in enumerate(odd_idx):
    a[idx] = odd_vals[i]
for i, idx in enumerate(even_idx):
    a[idx] = even_vals[i]

print(*a)
