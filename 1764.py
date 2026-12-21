n, m = map(int, input().split())
arrn = {input() for _ in range(n)}
arrm = [input() for _ in range(m)]
arrnew = []

cnt = 0
for elem in arrm:
    if elem in arrn :
        arrnew.append(elem)
        cnt += 1

arrnew.sort()
print(cnt)
for elem in arrnew :
    print(elem)
