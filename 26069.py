from sys import stdin

n = int(stdin.readline())
arr = {'ChongChong'}

for _ in range(n):
    a, b = stdin.readline().split()
    if a in arr or b in arr :
        arr.add(a)
        arr.add(b)
    
print(len(arr))

