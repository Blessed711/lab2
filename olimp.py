from operator import itemgetter

n = int(input())
scores = list(map(int, input().split()))

indexed = [(scores[i], i + 1) for i in range(n)]

indexed.sort(key=itemgetter(0), reverse=True)

for score, index in indexed:
    print(index, end=' ')
