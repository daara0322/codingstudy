n, k = map(int, input().split())
sumval = 1
lval = 1
aval = 1

for i in range(1, n+1):
    sumval *= i 

for i in range(1, n-k+1):
    lval *= i

for i in range(1, k+1):
    aval *= i 

print(sumval//(lval*aval))
