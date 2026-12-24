import sys
from collections import Counter

n = int(sys.stdin.readline())
arr = [int(sys.stdin.readline()) for _ in range(n)]

arr.sort()
cnt = Counter(arr)
freq = cnt.most_common()

print(round(sum(arr) / n))

print(arr[n // 2])

if len(freq) > 1 and freq[0][1] == freq[1][1]:
    print(freq[1][0])
else:
    print(freq[0][0])

print(arr[-1] - arr[0])