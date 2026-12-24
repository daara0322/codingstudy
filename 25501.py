n, m = map(int, input().split())
arr = []

def dfs(arr) :
    if len(arr) == m :
        print(*arr)
        return

    for i in range(1, n+1):
        if i in arr :
            continue

        arr.append(i)
        dfs(arr)
        arr.pop()

dfs(arr)