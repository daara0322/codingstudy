from collections import Counter
import sys

n, m = map(int, sys.stdin.readline().split())
arr = [sys.stdin.readline().strip() for _ in range(n)]
arr_new = []


for elem in arr :
    if len(elem) >= m :
        arr_new.append(elem)

cnt = Counter(arr_new)
freq = cnt.most_common()
freq.sort(key=lambda x: (-x[1], -len(x[0]), x[0]))

for elem in freq :
    print(elem[0])