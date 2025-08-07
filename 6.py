from operator import itemgetter

n = int(input())
a = list(map(int, input().split()))

indexed = [(num, i) for i, num in enumerate(a)]

def sort_key(x):
    val, idx = x
    if val % 2 == 0:
        return (1, val)
    else:
        return (0, -val)

indexed.sort(key=sort_key)

result = [x[0] for x in indexed]
print(*result)
