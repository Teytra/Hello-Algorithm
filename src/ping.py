from pythonping import ping
def ping_respond():
    def url_take():
        url = input("Url Giriniz\n-->")
        try:
            ping(url, count=1)
            return url
        except:
            print("Hatalı Url Lütfen Tekrar Giriniz")
            return url_take()
    

    url = url_take()
    def count_take():
        try:
            count = int(input("Adet Giriniz\n-->"))
            if count < 1:
                raise ProcessLookupError("Sayı Değeri En az 1 Olmalıdır")
            return count
        except ProcessLookupError as err:
            print(err)
            return count_take()
        except:
            print("Lütfen Sayı Giriniz")
            return count_take()
    count = count_take()
    ping(url,count=count, verbose=True)
    
ping_respond()