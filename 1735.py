A, B = map(int, input().split())
a, b = map(int, input().split())

val1 = B*b 
val2 = A*b + a*B

def fun(x, y) :
    while y != 0 :
        x, y = y, x%y
    return x 

print(val2//fun(val2, val1), val1//fun(val2, val1))