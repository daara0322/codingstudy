T = int(input())

for _ in range(T):
    s = input()
    arr = []
    bol = True

    for elem in s:
        if elem == '(':
            arr.append(elem)
        else:
            if len(arr) == 0:
                bol = False
                break
            else:
                arr.pop()

    if bol and len(arr) == 0:
        print('YES')
    else:
        print('NO')
        
    