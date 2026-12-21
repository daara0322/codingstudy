from collections import deque
import sys 
n = int(sys.stdin.readline())
Q = deque(range(1, n+1))
D = deque(sys.stdin.readline().split())
arr_new = []

while len(Q) > 0 :
    arr_new.append(Q.popleft())
    cnt1 = int(D.popleft())
    if cnt1 > 0 :
        Q.rotate(-cnt1+1)
        D.rotate(-cnt1+1)
    else :
        Q.rotate(-cnt1)
        D.rotate(-cnt1)
    
    

for elem in arr_new :
    print(elem, end=' ')
    
