n = int(input())

def fun(x):
    if x == 0 :
        return 0
    elif x == 1 :
        return 1 

    return fun(x-1)+fun(x-2)

print(fun(n))