import sys

n, m = map(int, sys.stdin.readline().split())

arr = [True]*(m+1)
arr[0] = arr[1] = False

for i in range(2, int(m**0.5)+1):
    if arr[i]:
        for j in range(i*i, m+1, i):
            arr[j] = False


for i in range(n, m+1):
    if arr[i] :
        print(i)
