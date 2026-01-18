from PyQt5.QtCore import Qt, QPointF
from PyQt5.QtGui import QPainterPath, QPen, QColor

class Rura:
    def __init__(self, punkty, grubosc=12, kolor=Qt.gray, zawor=False):
        self.punkty = [QPointF(float(p[0]),float(p[1])) for p in punkty]
        self.grubosc = grubosc
        self.kolor_rury = kolor
        self.kolor_cieczy = QColor(0, 180, 255)
        self.czy_plynie = False
        self.ma_zawor = zawor

    def ustaw_przeplyw (self, plynie):
        self.czy_plynie = plynie

    def draw (self, painter):
        if len(self.punkty) < 2:
            return
        path = QPainterPath()
        path.moveTo(self.punkty[0])
        for p in self.punkty [1:]:
            path.lineTo(p)

        pen_rura = QPen(self.kolor_rury, self.grubosc, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
        painter.setPen(pen_rura)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)

        if self.czy_plynie:
            pen_ciecz = QPen (self.kolor_cieczy, self.grubosc - 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(pen_ciecz)
            painter.drawPath(path)

        if self.ma_zawor:
            x = (self.punkty[0].x() + self.punkty[-1].x()) / 2
            y = (self.punkty[0].y() + self.punkty[-1].y()) / 2
            szer = 12
            wys = 30

            kolor_zaworu = QColor(50, 50, 50) if not self.czy_plynie else QColor(220, 220, 220)
            painter.setBrush(kolor_zaworu)
            painter.setPen(Qt.NoPen)
            painter.drawRect(int(x - szer / 2), int(y - wys / 2), szer, wys)