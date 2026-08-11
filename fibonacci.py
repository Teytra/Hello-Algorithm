def fibonacci():
    def sayi_alma():
        try:
            sayi = int(input("Fibonacci Değeri Bulunucak Sayıyı Giriniz (Uyarı 20 Sayısından Fazla Girilmesi Önerilmez)\n-->"))
            if sayi < 1:
                raise ProcessLookupError("Sayı Pozitif Olmalıdır")
            return sayi
        except ProcessLookupError as err:
            print(err)
            return sayi_alma()
        except:
            print("Lütfen Sayı Giriniz")
            return sayi_alma()
    sayi = sayi_alma()
    def fibonacci_islem(n):
        if n <= 1:
            return n
        return fibonacci_islem(n - 1) + fibonacci_islem(n - 2)
    for i in range(sayi):
        print(fibonacci_islem(i), end=" ")

fibonacci()