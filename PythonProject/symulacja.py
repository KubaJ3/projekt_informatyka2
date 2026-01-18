from PyQt5.QtWidgets import QWidget, QPushButton
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QPainter
from zbiornik import Zbiornik
from rura import Rura

class SymulacjaKaskady(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kaskada: Dol -> Gora")
        self.setFixedSize(1300, 750)
        self.setStyleSheet("background-color: #222;")

        self.z1 = Zbiornik(600, 50, nazwa="Zbiornik 1")
        self.z1.aktualna_ilosc = 100.0
        self.z1.aktualizuj_poziom()

        self.z2 = Zbiornik(400, 200, nazwa="Zbiornik 2")
        self.z3 = Zbiornik(800, 200, nazwa="Zbiornik 3")
        self.z4 = Zbiornik(200,350, nazwa="Zbiornik 4")
        self.z5 = Zbiornik(1000, 350, nazwa="Zbiornik 5")
        self.zbiorniki = [self.z1, self.z2, self.z3, self.z4, self.z5]

        self.kierunek_z1 = "lewo"

        self.btn_lewo = QPushButton("Z1 - LEWO", self)
        self.btn_lewo.setGeometry(50, 670, 120, 30)
        self.btn_lewo.setStyleSheet("background-color: #335577; color: white;")
        self.btn_lewo.clicked.connect(lambda: self.ustaw_kierunek("lewo"))

        self.btn_prawo = QPushButton("Z1 - PRAWO", self)
        self.btn_prawo.setGeometry(50, 630, 120, 30)
        self.btn_prawo.setStyleSheet("background-color: #553333; color: white;")
        self.btn_prawo.clicked.connect(lambda: self.ustaw_kierunek("prawo"))

        self.rura1_2 = Rura([
            self.z1.punkt_dol_srodek(),
            (self.z1.x - 80, self.z1.y + 150),
            self.z2.punkt_gora_srodek()
        ], zawor = True)

        self.rura1_3 = Rura([
            self.z1.punkt_dol_srodek(),
            (self.z1.x + 150, self.z1.y + 150),
            self.z3.punkt_gora_srodek()
        ], zawor = True)

        self.rura2_4 = Rura([
            self.z2.punkt_dol_srodek(),
            self.z4.punkt_gora_srodek()
        ])

        self.rura3_5 = Rura([
            self.z3.punkt_dol_srodek(),
            self.z5.punkt_gora_srodek()
        ])

        self.rury = [self.rura1_2, self.rura1_3, self.rura2_4, self.rura3_5]
        self.timer_flow = QTimer()
        self.timer_flow.timeout.connect(self.logika_przeplywu)
        self.timer_temp = QTimer()
        self.timer_temp.timeout.connect(self.logika_temperatury)
        self.timer_temp.start(100)

        self.btn = QPushButton("START / STOP", self)
        self.btn.setGeometry(50, 710, 120, 30)
        self.btn.setStyleSheet("background-color: #444; color: white;")
        self.btn.clicked.connect(self.przelacz_symulacje)

        self.btn_z1_plus = QPushButton("[+] Z1", self)
        self.btn_z1_plus.setGeometry(180, 710, 60, 30)
        self.btn_z1_plus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z1_plus.clicked.connect(lambda: self.reczne_napelnij(self.z1))

        self.btn_z1_minus = QPushButton("[-] Z1", self)
        self.btn_z1_minus.setGeometry(250, 710, 60, 30)
        self.btn_z1_minus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z1_minus.clicked.connect(lambda: self.reczne_oproznij(self.z1))

        self.btn_z2_plus = QPushButton("[+] Z2", self)
        self.btn_z2_plus.setGeometry(330, 710, 60, 30)
        self.btn_z2_plus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z2_plus.clicked.connect(lambda: self.reczne_napelnij(self.z2))

        self.btn_z2_minus = QPushButton("[-] Z2", self)
        self.btn_z2_minus.setGeometry(400, 710, 60, 30)
        self.btn_z2_minus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z2_minus.clicked.connect(lambda: self.reczne_oproznij(self.z2))

        self.btn_z3_plus = QPushButton("[+] Z3", self)
        self.btn_z3_plus.setGeometry(480, 710, 60, 30)
        self.btn_z3_plus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z3_plus.clicked.connect(lambda: self.reczne_napelnij(self.z3))

        self.btn_z3_minus = QPushButton("[-] Z3", self)
        self.btn_z3_minus.setGeometry(550, 710, 60, 30)
        self.btn_z3_minus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z3_minus.clicked.connect(lambda: self.reczne_oproznij(self.z3))

        self.btn_z4_plus = QPushButton("[+] Z4", self)
        self.btn_z4_plus.setGeometry(630, 710, 60, 30)
        self.btn_z4_plus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z4_plus.clicked.connect(lambda: self.reczne_napelnij(self.z4))

        self.btn_z4_minus = QPushButton("[-] Z4", self)
        self.btn_z4_minus.setGeometry(700, 710, 60, 30)
        self.btn_z4_minus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z4_minus.clicked.connect(lambda: self.reczne_oproznij(self.z4))

        self.btn_z5_plus = QPushButton("[+] Z5", self)
        self.btn_z5_plus.setGeometry(780, 710, 60, 30)
        self.btn_z5_plus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z5_plus.clicked.connect(lambda: self.reczne_napelnij(self.z5))

        self.btn_z5_minus = QPushButton("[-] Z5", self)
        self.btn_z5_minus.setGeometry(850, 710, 60, 30)
        self.btn_z5_minus.setStyleSheet("background-color: #444; color: white;")
        self.btn_z5_minus.clicked.connect(lambda: self.reczne_oproznij(self.z5))

        self.btn_z1_heat = QPushButton("[+] T1", self)
        self.btn_z1_heat.setGeometry(180, 670, 60, 30)
        self.btn_z1_heat.setStyleSheet("background-color: #444; color: white;")
        self.btn_z1_heat.clicked.connect(lambda: self.ustaw_grzanie(self.z1, True))

        self.btn_z1_cool = QPushButton("[-] T1", self)
        self.btn_z1_cool.setGeometry(250, 670, 60, 30)
        self.btn_z1_cool.setStyleSheet("background-color: #444; color: white;")
        self.btn_z1_cool.clicked.connect(lambda: self.ustaw_grzanie(self.z1, False))

        self.btn_z2_heat = QPushButton("[+] T2", self)
        self.btn_z2_heat.setGeometry(330, 670, 60, 30)
        self.btn_z2_heat.setStyleSheet("background-color: #444; color: white;")
        self.btn_z2_heat.clicked.connect(lambda: self.ustaw_grzanie(self.z2, True))

        self.btn_z2_cool = QPushButton("[-] T2", self)
        self.btn_z2_cool.setGeometry(400, 670, 60, 30)
        self.btn_z2_cool.setStyleSheet("background-color: #444; color: white;")
        self.btn_z2_cool.clicked.connect(lambda: self.ustaw_grzanie(self.z2, False))

        self.btn_z3_heat = QPushButton("[+] T3", self)
        self.btn_z3_heat.setGeometry(480, 670, 60, 30)
        self.btn_z3_heat.setStyleSheet("background-color: #444; color: white;")
        self.btn_z3_heat.clicked.connect(lambda: self.ustaw_grzanie(self.z3, True))

        self.btn_z3_cool = QPushButton("[-] T3", self)
        self.btn_z3_cool.setGeometry(550, 670, 60, 30)
        self.btn_z3_cool.setStyleSheet("background-color: #444; color: white;")
        self.btn_z3_cool.clicked.connect(lambda: self.ustaw_grzanie(self.z3, False))

        self.btn_z4_heat = QPushButton("[+] T4", self)
        self.btn_z4_heat.setGeometry(630, 670, 60, 30)
        self.btn_z4_heat.setStyleSheet("background-color: #444; color: white;")
        self.btn_z4_heat.clicked.connect(lambda: self.ustaw_grzanie(self.z4, True))

        self.btn_z4_cool = QPushButton("[-] T4", self)
        self.btn_z4_cool.setGeometry(700, 670, 60, 30)
        self.btn_z4_cool.setStyleSheet("background-color: #444; color: white;")
        self.btn_z4_cool.clicked.connect(lambda: self.ustaw_grzanie(self.z4, False))

        self.btn_z5_heat = QPushButton("[+] T5", self)
        self.btn_z5_heat.setGeometry(780, 670, 60, 30)
        self.btn_z5_heat.setStyleSheet("background-color: #444; color: white;")
        self.btn_z5_heat.clicked.connect(lambda: self.ustaw_grzanie(self.z5, True))

        self.btn_z5_cool = QPushButton("[-] T5", self)
        self.btn_z5_cool.setGeometry(850, 670, 60, 30)
        self.btn_z5_cool.setStyleSheet("background-color: #444; color: white;")
        self.btn_z5_cool.clicked.connect(lambda: self.ustaw_grzanie(self.z5, False))

        self.btn_z1_stopT = QPushButton("STOP T1", self)
        self.btn_z1_stopT.setGeometry(180, 630, 130, 30)
        self.btn_z1_stopT.setStyleSheet("background-color: #662222; color: white;")
        self.btn_z1_stopT.clicked.connect(lambda: self.stop_temp(self.z1))

        self.btn_z2_stopT = QPushButton("STOP T2", self)
        self.btn_z2_stopT.setGeometry(330, 630, 130, 30)
        self.btn_z2_stopT.setStyleSheet("background-color: #662222; color: white;")
        self.btn_z2_stopT.clicked.connect(lambda: self.stop_temp(self.z2))

        self.btn_z3_stopT = QPushButton("STOP T3", self)
        self.btn_z3_stopT.setGeometry(480, 630, 130, 30)
        self.btn_z3_stopT.setStyleSheet("background-color: #662222; color: white;")
        self.btn_z3_stopT.clicked.connect(lambda: self.stop_temp(self.z3))

        self.btn_z4_stopT = QPushButton("STOP T4", self)
        self.btn_z4_stopT.setGeometry(630, 630, 130, 30)
        self.btn_z4_stopT.setStyleSheet("background-color: #662222; color: white;")
        self.btn_z4_stopT.clicked.connect(lambda: self.stop_temp(self.z4))

        self.btn_z5_stopT = QPushButton("STOP T5", self)
        self.btn_z5_stopT.setGeometry(780, 630, 130, 30)
        self.btn_z5_stopT.setStyleSheet("background-color: #662222; color: white;")
        self.btn_z5_stopT.clicked.connect(lambda: self.stop_temp(self.z5))

        self.running = False
        self.flow_speed = 0.8

    def reczne_napelnij(self, zbiornik):
        zbiornik.napelnij_do_pelna()
        self.update()

    def reczne_oproznij(self, zbiornik):
        zbiornik.oproznij()
        self.update()

    def przelacz_symulacje(self):
        if self.running:
            self.timer_flow.stop()
        else:
            self.timer_flow.start(20)
        self.running = not self.running

    def logika_przeplywu(self):
        if not self.z1.czy_pusty():

            if self.kierunek_z1 == "lewo" and not self.z2.czy_pelny():
                ilosc = self.z1.usun_ciecz(self.flow_speed)
                self.z2.dodaj_ciecz(ilosc, self.z1.temperatura)
                self.rura1_2.ustaw_przeplyw(True)
                self.rura1_3.ustaw_przeplyw(False)

            elif self.kierunek_z1 == "prawo" and not self.z3.czy_pelny():
                ilosc = self.z1.usun_ciecz(self.flow_speed)
                self.z3.dodaj_ciecz(ilosc, self.z1.temperatura)
                self.rura1_3.ustaw_przeplyw(True)
                self.rura1_2.ustaw_przeplyw(False)
        else:
            self.rura1_2.ustaw_przeplyw(False)
            self.rura1_3.ustaw_przeplyw(False)

        if not self.z2.czy_pusty() and not self.z4.czy_pelny():
            ilosc = self.z2.usun_ciecz(self.flow_speed)
            self.z4.dodaj_ciecz(ilosc, self.z2.temperatura)
            self.rura2_4.ustaw_przeplyw(True)
        else:
            self.rura2_4.ustaw_przeplyw(False)

        if not self.z3.czy_pusty() and not self.z5.czy_pelny():
            ilosc = self.z3.usun_ciecz(self.flow_speed)
            self.z5.dodaj_ciecz(ilosc, self.z3.temperatura)
            self.rura3_5.ustaw_przeplyw(True)
        else:
            self.rura3_5.ustaw_przeplyw(False)
        self.update()

    def logika_temperatury(self):
        for z in self.zbiorniki:
            z.aktualizuj_temperature()
        self.update()

    def ustaw_grzanie(self, zbiornik, grzanie):
        if grzanie:
            zbiornik.moc_grzalki = 0.2
            zbiornik.moc_chlodnicy = 0.0
        else:
            zbiornik.moc_chlodnicy = 0.2
            zbiornik.moc_grzalki = 0.0

    def stop_temp(self, zbiornik):
        zbiornik.moc_grzalki = 0.0
        zbiornik.moc_chlodnicy = 0.0

    def ustaw_kierunek(self, kierunek):
        self.kierunek_z1 = kierunek
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        for r in self.rury:
            r.draw(p)
        for z in self.zbiorniki:
            z.draw(p)