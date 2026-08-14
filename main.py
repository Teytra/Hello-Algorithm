import subprocess
def main():
    def request():
        def tercih():
            istek = input("Ping Atma(A)\nFibonacci(B)\nYazı Hizalama(C)\n31 Laneti(D)\n-->").upper()
            return istek

        talep = tercih()
        while True:
            if talep == 'A':
                break
            elif talep == 'B':
                break
            elif talep == 'C':
                break
            elif talep == 'D':
                break
            else:
                print("Lütfen Seçenekteki Karakterler Dışına Çıkmayın")
                talep = tercih()
        return talep
    request = request()
    def orientation(i):
        if i == 'A':
            subprocess.run(["python", "ping.py"])
        elif i == 'B':
            subprocess.run(["python", "fibonacci.py"])
        elif i == 'C':
            subprocess.run(["python", "hiza.py"])
        elif i == 'D':
            subprocess.run(["python", "otuzbir.py"])
    orientation(request)
main()