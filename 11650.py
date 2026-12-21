n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

arr.sort()

for elem in arr :
    for elem1 in elem :
        print(elem1, end=' ')

    print()
