n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
    min_idx = i

    for j in range(i+1, n):
        if arr[j][1] < arr[min_idx][1] :
            max_idx = j

    arr[min_idx], arr[i] = arr[i], arr[min_idx]

for elem in arr :
    for elem2 in elem :
        print(elem2, end=' ')
    print()