from math import isqrt

n = int(input())

for _ in range(n):
    a = int(input())

    if a < 2:
        a = 2

    while True:
        bol = True

        for i in range(2, isqrt(a) + 1):
            if a % i == 0:
                bol = False
                break

        if bol == False:
            a += 1
        else:
            print(a)
            break
            