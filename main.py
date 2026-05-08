class Animal:
    def __init__(self, turi, soni):
        self.turi = turi
        self.soni = soni

    def info(self):
        print(f"{self.turi} - soni: {self.soni}")


class Farm:
    def __init__(self, nomi, hayvonlar=[]):
        self.nomi = nomi
        self.hayvonlar = hayvonlar

    def hayvon_qoshish(self, hayvon):
        self.hayvonlar.append(hayvon)
        print(f"Yangi hayvon qo'shildi: {hayvon.turi}")

    def ferma_info(self):
        print(f"Ferma: {self.nomi}")

        for hayvon in self.hayvonlar:
            hayvon.info()


a1 = Animal("Sigir", 10)
a2 = Animal("Qo'y", 45)

roy = [a1, a2]

f1 = Farm("Barakali Ferma", roy)
f1.ferma_info()

a3 = Animal("Echki", 12)
f1.hayvon_qoshish(a3)
