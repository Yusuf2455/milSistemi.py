def milsistemi():
    gidilenyerler = []
    print("*--Kampanya Mil Sistemine HoşGeldiniz--*\n")

    milbakiye = 1000
    while True:
        kod = input("Bonus Mil kodunu Giriniz:(Bonus kod yoksa *yok* yazınız): ")
        if kod == "mil24":
            milbakiye = (milbakiye + 500)
            print("Bonus Uygulandı İyi Uçuşlar!\n")
            print("Yeni Mil Bakiyeniz:",milbakiye)
            break
        elif kod == "yok":
            print("İşleminize Bonus Olmadan Devam Ediliyor...\n")
            break
        else:
            print("Hatalı Bonus İşlemi Lütfen Tekrar Deneyiniz!")

    while True:
        rota = int(input("\n+--Faydalanmak İstediğiniz Rota --+\n1.Rota1:İstanbul-Seul(700 mil)\n2.Rota2:İstanbul-Budapeşte(500 mil)\n3.Rota3:İstanbul-Saraybosna(250 mil)\nRota Giriniz:\n"))

        if rota == 1:
            milbakiye = (milbakiye - 700)
            print("Kalan Mil'iniz:",milbakiye)
            gidilenyerler.append("İstanbul-Seul")
            break
        elif rota == 2:
            milbakiye = (milbakiye - 500)
            print("Kalan Mil'iniz:",milbakiye)
            gidilenyerler.append("İstanbul-Budapeşte")
            break
        elif rota == 3:
            milbakiye = (milbakiye - 250)
            print("Kalan Mil'iniz:",milbakiye)
            gidilenyerler.append("İstanbul-Saraybosna")
            break
        else:
            print("-Hatalı İşlem Yaptınız Lütfen Tekrar Deneyin-")


    print("\n*--""seçilen Rota Hatıra Uçuşunuza Eklenmiştir--*\n\n--Hatıra Rotalarım--\n",gidilenyerler)
    print("\n")
    print("*Yeni Kampanyalarda Tekrar Görüşmek Üzere*\n         Türk Hava Yolları")

milsistemi()


