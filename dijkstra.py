def dijkstra(graf, baslangic, varis, kriter):
    mesafeler = {durak: float("inf") for durak in graf}
    mesafeler[baslangic] = 0

    oncekiler = {durak: [] for durak in graf}
    ziyaret_edilmemis = set(graf.keys())

    while ziyaret_edilmemis:
        mevcut = min(
            ziyaret_edilmemis,
            key=lambda durak: mesafeler[durak]
        )

        if mesafeler[mevcut] == float("inf"):
            break

        ziyaret_edilmemis.remove(mevcut)

        for komsu, bilgiler in graf[mevcut].items():
            if komsu not in ziyaret_edilmemis:
                continue

            deger = bilgiler[kriter]
            yeni_maliyet = mesafeler[mevcut] + deger

            if yeni_maliyet < mesafeler[komsu]:
                mesafeler[komsu] = yeni_maliyet
                oncekiler[komsu] = [mevcut]

            elif yeni_maliyet == mesafeler[komsu]:
                if mevcut not in oncekiler[komsu]:
                   oncekiler[komsu].append(mevcut)

    def rotalari_bul(durak):
        if durak == baslangic:
            return [[baslangic]]

        bulunan_rotalar = []

        for onceki_durak in oncekiler[durak]:
            onceki_rotalar = rotalari_bul(onceki_durak)

            for rota in onceki_rotalar:
                bulunan_rotalar.append(rota + [durak])

        return bulunan_rotalar

    if mesafeler[varis] == float("inf"):
        return [], float("inf")

    rotalar = rotalari_bul(varis)

    return rotalar, mesafeler[varis]