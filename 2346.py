from collections import deque
import sys 
n = int(sys.stdin.readline())
Q = deque(enumerate(map(int, sys.stdin.readline().split()), start=1))
arr_new = []

while Q :
    num, cnt = Q.popleft()
    arr_new.append(num)

    if cnt > 0 :
        Q.rotate(-cnt+1)
    else :
        Q.rotate(-cnt)

    
print(*arr_new)
    
