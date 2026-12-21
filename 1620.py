n, m = map(int, input().split())
dic1 = {}
dic2 = {}
for i in range(1, n+1):
    name = input()
    dic1[i] = name
    dic2[name] = i

arrm = [input() for _ in range(m)]

for elem in arrm : 
    if elem.isdigit():
        print(dic1[int(elem)])
    else :
        print(dic2[elem])
