import sys

n = int(input())
arr = list(map(int, sys.stdin.readline().split()))

arrnew = sorted(set(arr))

dic = {}
for i in range(len(arrnew)) :
    dic[arrnew[i]] = i

for elem in arr :
    print(dic[elem], end=' ')