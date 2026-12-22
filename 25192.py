n = int(input())
arr = set()
cnt = 0

for i in range(n):
    st = input()
    if st == 'ENTER' :
        arr.clear()
    elif st in arr :
        continue
    else :
        arr.add(st)
        cnt += 1

print(cnt)
    

