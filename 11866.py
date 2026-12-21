from collections import deque

n, k = map(int, input().split())
Q = deque(range(1, n+1))
arr = []

while len(Q) > 0 :
    Q.rotate(-(k-1))
    arr.append(Q.popleft())


print('<'+', '.join(map(str, arr))+ '>')

