
def f(s, c):
    c=c*100
    tender = [0, 0, 0, 0, 0, 0]
    if (s==1):
        return [0, 0, 0, 0, 0, c]
    elif (s==2):
        for index, i in enumerate([100, 50, 25, 10, 5, 1]):
                #tell loop position, keep track of where it is and tell
            if (i > c):
                continue
            else:
                tender[index] = int(c/i)
                c = c - (i*(int(c/i)))
        return tender
    else:
        return []

print(f(2, 0.83))
    



