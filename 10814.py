n = int(input())
arr = [list(input().split()) for _ in range(n)]

arr.sort(key=lambda x : int(x[0]))

for elem in arr :
    for elem2 in elem :
        print(elem2, end=' ')
    print()