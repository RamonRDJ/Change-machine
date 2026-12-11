#[Dollar, halfDollar, Quarter, Dime, Nickle, Penny]

def f(s,c):
    #c is the price in cents
    #s is the type of change, 1;most change, 2: least change
    #needs to return the exact change in tender
    tender = [0,0,0,0,0,0]
    if (s == 1):
        tender [5] = c
        return tender
    elif (s == 2):
        for index, i in enumerate([100, 50, 25, 10, 5, 1]):
            if (i>c):
                #go to the next coin
                continue
            else:
                #i<=c
                #c/i is the amount of the tender I used
                c = c - (i*(int(c/i)))
                #should change the list
                tender[index] = int(c/i)
            return tender
        else:
            return []