import sys 

n = int(sys.stdin.readline())
arr = list(map(int, sys.stdin.readline().split()))
arr_new = []
cnt = 1 


for elem in arr :
    if elem == cnt :
        cnt += 1 
    else :
        arr_new.append(elem)

    while arr_new and arr_new[-1] == cnt:
        arr_new.pop()
        cnt += 1


if cnt == n+1 :
    print('Nice')
else :
    print('Sad')