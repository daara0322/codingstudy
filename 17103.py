import sys

arr = [True]*1000001
arr[0] = arr[1] = False



for i in range(2, int(1000000**0.5)+1) :
    if arr[i] :
        for j in range(i*i, 1000001, i):
            arr[j] = False

T = int(sys.stdin.readline())

for _ in range(T):
    n = int(sys.stdin.readline())
    cnt = 0

    for i in range(2, n//2+1) :
        if arr[i] and arr[n-i] :
            cnt += 1

    print(cnt)

    