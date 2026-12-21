from collections import deque
import sys 

n = int(sys.stdin.readline())
Q = deque()

for _ in range(n):
    arr = list(map(int, sys.stdin.readline().split()))

    if arr[0] == 1 :
        Q.appendleft(arr[1])

    elif arr[0] == 2:
        Q.append(arr[1])

    elif arr[0] == 3:
        if Q :
            print(Q.popleft())
        else :
            print(-1)

    elif arr[0] == 4:
        if Q :
            print(Q.pop())
        else :
            print(-1)

    elif arr[0] == 5 :
        print(len(Q))

    elif arr[0] == 6 :
        if Q :
            print(0)
        else :
            print(1)

    elif arr[0] == 7 :
        if Q :
            print(Q[0])
        else :
            print(-1)

    elif arr[0] == 8 :
        if Q :
            print(Q[-1])
        else :
            print(-1)
