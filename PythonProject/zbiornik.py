from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPen

class Zbiornik:
    def __init__(self, x, y, width=100, height=140, nazwa=""):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.nazwa = nazwa
        self.pojemnosc = 100.0
        self.aktualna_ilosc = 0.0
        self.poziom = 0.0
        self.temperatura = 20.0
        self.moc_grzalki = 0.0
        self.moc_chlodnicy = 0.0

    def dodaj_ciecz(self, ilosc, temp_doplywu):
        if ilosc <= 0:
            return 0.0
        wolne = self.pojemnosc - self.aktualna_ilosc
        dodano = min(ilosc, wolne)

        if dodano <= 0:
            return 0.0
        energia_stara = self.aktualna_ilosc * self.temperatura
        energia_nowa = dodano * temp_doplywu

        self.aktualna_ilosc += dodano
        self.temperatura = (energia_stara + energia_nowa) / self.aktualna_ilosc
        self.aktualizuj_poziom()
        return dodano

    def usun_ciecz(self, ilosc):
        usunieto = min(ilosc, self.aktualna_ilosc)
        self.aktualna_ilosc -= usunieto
        self.aktualizuj_poziom()
        return usunieto

    def aktualizuj_poziom(self):
        self.poziom = self.aktualna_ilosc / self.pojemnosc

    def czy_pusty(self):
        return self.aktualna_ilosc <= 0.1

    def czy_pelny(self):
        return self.aktualna_ilosc >= self.pojemnosc - 0.1

    def punkt_gora_srodek(self):
        return (self.x + self.width / 2, self.y)

    def punkt_dol_srodek(self):
        return (self.x + self.width / 2, self.y + self.height)

    def napelnij_do_pelna(self):
        self.aktualna_ilosc = self.pojemnosc
        self.aktualizuj_poziom()

    def oproznij(self):
        self.aktualna_ilosc = 0.0
        self.aktualizuj_poziom()

    def procent(self):
        return int(self.poziom * 100)

    def aktualizuj_temperature(self):
        self.temperatura += self.moc_grzalki
        self.temperatura -= self.moc_chlodnicy
        self.temperatura = max(0.0, min(100.0, self.temperatura))

    def kolor_cieczy(self):
        t = self.temperatura / 100.0
        r = int(255 * t)
        g = int(255 * (1 - abs(t - 0.5) * 2))
        b = int(255 * (1 - t))

        return QColor(r, g, b, 200)

    def draw(self, painter):
        if self.poziom > 0:
            h_cieczy = self.height * self.poziom
            y_start = self.y + self.height - h_cieczy
            painter.setPen(Qt.NoPen)
            painter.setBrush(self.kolor_cieczy())
            painter.drawRect(
                int(self.x + 3),
                int(y_start),
                int(self.width - 6),
                int(h_cieczy - 2)
            )

        pen = QPen(Qt.white, 4)
        pen.setJoinStyle(Qt.MiterJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(
            int(self.x),
            int(self.y),
            int(self.width),
            int(self.height)
        )

        painter.setPen(Qt.white)
        painter.drawText(
            int(self.x),
            int(self.y - 10),
            self.nazwa
        )

        painter.setPen(Qt.white)
        x_txt = int(self.x + self.width + 10)
        y_center = self.y + self.height / 2
        painter.drawText(
            x_txt,
            int(y_center - 5),
            f"{self.procent():.0f} %"
        )
        painter.drawText(
            x_txt,
            int(y_center + 15),
            f"{self.temperatura:.1f} °C"
        )