
def f(s, c, p):
    #c: cash that customer paid
    #p: price of the items
    t=c-p
    t=t*100
    tender = [0, 0, 0, 0, 0, 0]
    if (s==1):
        return [0, 0, 0, 0, 0, t]
    elif (s==2):
        for index, i in enumerate([100, 50, 25, 10, 5, 1]):
                #tell loop position, keep track of where it is and tell
            if (i > t):
                continue
            else:
                tender[index] = int(t/i)
                t = t - (i*(int(t/i)))
        return tender
    else:
        return []

