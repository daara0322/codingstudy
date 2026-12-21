import sys
from collections import Counter

n = int(sys.stdin.readline())
arrn = list(map(int, sys.stdin.readline().split()))
cnt = Counter(arrn)
m = int(sys.stdin.readline())
arrm = list(map(int, sys.stdin.readline().split()))

for elem in arrm :
    print(cnt[elem], end=' ')