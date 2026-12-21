n = int(input())
arr = [int(input()) for _ in range(n)]
arr_new = []

def fun(x, y):
    while y != 0:
        x, y = y, x%y
    return x
    
for i in range(1, len(arr)):
    arr_new.append(arr[i] - arr[i-1])

gcd = arr_new[0]

for i in range(1, len(arr_new)) :
    gcd = fun(gcd, arr_new[i])

cnt = 0

for elem in arr_new :
    cnt += (elem //gcd) -1

print(cnt)