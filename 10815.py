import sys

n = int(sys.stdin.readline())
arrn = set(map(int, sys.stdin.readline().split()))

m = int(sys.stdin.readline())
arrm = list(map(int, sys.stdin.readline().split()))

for elem in arrm:
    if elem in arrn:
        print(1, end=' ')
    else:
        print(0, end=' ')