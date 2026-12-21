n = int(input())
dic = {}

for _ in range(n):
    name, state = input().split()
    dic[name] = state

for k, v in sorted(dic.items(), reverse=True) :
    if v == 'enter' :
        print(k)