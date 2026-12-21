T = int(input())

def fun(x, y):
    while y != 0 :
        x, y = y, x%y
    return x

for _ in range(T):
    a, b = map(int, input().split())
    cnt = 1 
    val = (a*b)//fun(a, b)
    print(val)
    

