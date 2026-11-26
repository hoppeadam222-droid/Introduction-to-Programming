values = [2, 4, 4, 4, 5, 5, 7, 9]

def mean(values):
    sum = 0
    for i in values:
        sum = sum + i
        delitel = len(values)
    arit_prumer = sum/delitel
    return arit_prumer

print(mean(values))