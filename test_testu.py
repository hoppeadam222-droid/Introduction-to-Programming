class Kosik:
    def __init__(self, polozky):
        self.polozky = polozky

    def pridej(self, x):
        self.polozky.append(x)

a = [1]
k1 = Kosik(a)
k2 = Kosik(a)
k1.pridej(2)
k2.pridej(3)
print(len(k1.polozky), a[2])