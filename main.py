# 9-m
class Dars:
    def __init__(self, nomi, soat):
        self.nomi = nomi
        self.__soat = soat

    def oshir(self, n):
        self.__soat += n

    def kamaytir(self, n):
        self.__soat -= n

    def info(self):
        print(f"Dars: {self.nomi}")
        print(f"Soat: {self.__soat}")


d1 = Dars("Matematika", 2)
d1.info()

d1.oshir(1)
d1.info()

d1.kamaytir(1)
d1.info()


# 20-m
class Internet:
    def __init__(self, egasi, mb):
        self.egasi = egasi
        self.__mb = mb

    def qosh(self, mb):
        self.__mb += mb

    def ishlat(self, mb):
        self.__mb -= mb

    def info(self):
        print(f"Egasi: {self.egasi}")
        print(f"Qolgan MB: {self.__mb}")


i1 = Internet("Ali", 1000)
i1.info()

i1.ishlat(200)
i1.info()

i1.qosh(500)
i1.info()
