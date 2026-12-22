import sys
from collections import deque

n = int(sys.stdin.readline())
arrA = list(map(int, sys.stdin.readline().split()))
arrB = list(map(int, sys.stdin.readline().split()))

m = int(sys.stdin.readline())
arrC = list(map(int, sys.stdin.readline().split()))

Q = deque()
result = []

for i in range(n):
    if arrA[i] == 0:
        Q.append(arrB[i])

for val in arrC:
    Q.appendleft(val)
    result.append(Q.pop())

print(*result)

