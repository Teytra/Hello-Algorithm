def hiza():
    def get_yazi():
        try:
            hata = 0
            yazi = input("Yazı Giriniz\n-->")
            for i in yazi:
                try:
                    i = int(i)
                    hata = 1
                except:
                    0
            if hata == 1:
                raise ProcessLookupError("Yazı İçinde Rakam Bulunmamalı")
            return yazi
        except ProcessLookupError as err:
            print(err)
            return get_yazi()
    yazi = get_yazi()
    def yazi_hizalama(i):
        indexel_uzunluk = len(i) - 1
        silinicek = 0
        for e in range(indexel_uzunluk +1):
            yeni_yazi = i[silinicek:]
            silinicek += 1
            print(yeni_yazi, end=" ")
        ters_yazi = i[::-1]
        silinicek = 1
        for e in range(indexel_uzunluk + 1):
            yeni_yazi = ters_yazi[:silinicek]
            silinicek += 1
            print(yeni_yazi, end=" ") 
    yazi_hizalama(yazi)
hiza()