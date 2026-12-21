while True :
    s = input()

    if s =='.' :
        break

    arr = []
    bol = True 

    for elem in s :
        if elem == '(' or elem =='[' :
            arr.append(elem)

        elif elem == ')':
            if len(arr) == 0 :
                bol = False 
                break
            if arr[-1] == '(' :
                arr.pop()
            else :
                bol = False 
                break

        elif elem == ']' :
            if len(arr) == 0 :
                bol = False 
                break
            if arr[-1] == '[' :
                arr.pop()
            else :
                bol = False 
                break


    if bol and len(arr) == 0:
        print('yes')
    else :
        print('no')





        


    
