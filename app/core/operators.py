print("======= Tebak Angka =======")
while True:
    angka = int(input("Masukkan angka: "))

    if angka == 7:
        print("Jawaban Anda benar!")
        break
    else:
        print("Kamu kurang beruntung, coba lagi!", angka)