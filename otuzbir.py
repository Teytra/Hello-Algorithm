def otuzbir():
    def sayi_alma():
        try:
            sayi = int(input("Sayı Giriniz\n-->"))
            return sayi
        except:
            print("Lütfen Sayı Giriniz")
            return sayi_alma()

    sayi = sayi_alma()
    def sayi_islem(i):
        if i < 0:
            otuzbir = (i - i) + 31
        elif i > 0:
            otuzbir = i - (i - 31)
        else:
            otuzbir = i + 31
        return otuzbir
    otuzbir = sayi_islem(sayi)
    print(otuzbir)
otuzbir()