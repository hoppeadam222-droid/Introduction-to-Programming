values = [2, 4, 4, 4, 5, 5, 7, 9]

def mean(values):
    sum = 0
    for i in values:
        sum = sum + i
        delitel = len(values)
    arit_prumer = sum/delitel
    return arit_prumer

def median(values):
    if len(values) % 2 != 0:
        clen = len(values)//2
        med = values[clen]
    else:
        cleny = len(values)//2
        med = (values[cleny - 1] + values[cleny + 1])/2
    return med

prumer = mean(values)
print(prumer)
print(median(values))
