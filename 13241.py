A, B = map(int, input().split())
C = A*B
while B != 0:
    A, B = B, A%B
print(C//A)