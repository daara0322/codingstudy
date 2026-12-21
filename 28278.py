import sys

n = int(sys.stdin.readline())
arr = []

        
for _ in range(n):
    a = list(map(int, sys.stdin.readline().split()))

    if a[0] == 1 :
        arr.append(a[1])

    if a[0] == 2 :
        if len(arr) >= 1 :
            print(arr.pop())
        else :
            print(-1)

    elif a[0] == 3 :
        print(len(arr))

    elif a[0] == 4 :
        if len(arr) == 0 :
            print(1)
        else :
            print(0)

    elif a[0] == 5 :
        if len(arr) != 0:
            print(arr[len(arr)-1])
        else :
            print(-1)
    
                  



