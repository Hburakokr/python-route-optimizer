from collections import deque

def bfs(graf, baslangic, varis):
    kuyruk = deque()
    kuyruk.append(([baslangic], 0, None))

    en_az_aktarma = None
    bulunan_rotalar = []

    while kuyruk:
        rota, aktarma_sayisi, onceki_ulasim = kuyruk.popleft()
        mevcut = rota[-1]

        if en_az_aktarma is not None:
            if aktarma_sayisi > en_az_aktarma:
                continue

        if mevcut == varis:

            if en_az_aktarma is None or aktarma_sayisi < en_az_aktarma:
                en_az_aktarma = aktarma_sayisi
                bulunan_rotalar = [rota]

            elif aktarma_sayisi == en_az_aktarma:
                if rota not in bulunan_rotalar:
                    bulunan_rotalar.append(rota)

            continue

        for komsu, bilgiler in graf[mevcut].items():
            if komsu not in rota:
                ulasim = bilgiler["ulasim"]

                yeni_aktarma = aktarma_sayisi

                if onceki_ulasim is not None:
                    if ulasim != onceki_ulasim:
                        yeni_aktarma += 1

                yeni_rota = rota + [komsu]

                kuyruk.append((
                    yeni_rota,
                    yeni_aktarma,
                    ulasim
                ))

    return bulunan_rotalar
