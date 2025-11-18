def Biodata(tahunLahir, Namaku, Asal):
    tahun_sekarang = 2020
    Umurku = tahun_sekarang - tahunLahir

    print("Perkenalkan Nama Saya :", Namaku)
    print("Umur Saya :", Umurku)
    print("Saya Adalah Angkatan :", tahun_sekarang)
    print("Asal Saya dari :", Asal)

tahunLahir = int(input())
Namaku = input().strip()
Asal = input().strip()

Biodata(tahunLahir, Namaku, Asal)