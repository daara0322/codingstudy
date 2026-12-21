import sys 
from collections import deque

n = int(sys.stdin.readline())
Q = deque(range(1, n+1))

while len(Q) > 1 :
    Q.popleft()
    Q.rotate(-1) #Q.append(Q.popleft())

print(Q[0])
