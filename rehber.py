import json

class Telefonrehber:
    def __init__(self):
        self.rehber = {}
        self.verileriyukle()

    def verileriyukle(self):

        try:
            with open('rehber.json' , 'r' , encoding="utf-8") as dosya:
                self.rehber = json.load(dosya)
        except:
            self.rehber = {}

    def kisi_ekle(self):
        kontrol = input("Eklemek istediginiz kisinin numarasini giriniz")
        if kontrol in self.rehber:
            print("Bu kisi zaten kayitli")
            return
        ad = input("Kisinin adini giriniz")
        soyad = input("Kisinin soyadini giriniz")
        notu = input("Kisinin notuni giriniz")

        self.rehber[kontrol] = {"ad": ad, "soyad": soyad, "not": notu}
        print("listeye eklendi")

    def kaydetme(self):
        with open("rehber.json" , 'w' , encoding='utf-8') as dosya:
            json.dump(self.rehber, dosya, ensure_ascii=False, indent=4)
            print("Degisiklikler kaydedildi")

    def rehberi_listele(self):
        if not self.rehber:
            print("Rehberinizde kimse kayitli degil")
            return
        print(json.dumps(self.rehber, indent=4, ensure_ascii=False))

    def kisi_sil(self):
        numara = input("Silmek istediğiniz kişinin numarasını giriniz: ")

        if numara in self.rehber:
            del self.rehber[numara]
            print("kayıt silindi")
        else:
            print("Hata: Bu numara rehberde bulunamadı.")

sistem = Telefonrehber()

while True:
    cevap = input("Yapmak istediginiz islemi seciniz  ekle: 1 listele: 2  kaydet: 3 silmek icin : 4 cikis 5")
    if cevap == "1":
        sistem.kisi_ekle()
    elif cevap == "2":
        sistem.rehberi_listele()
    elif cevap == "3":
        sistem.kaydetme()
    elif cevap == "4":
        sistem.kisi_sil()
    elif cevap == "5":
        break




