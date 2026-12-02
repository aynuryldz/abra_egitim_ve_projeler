import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


class App(QDialog):
    def __init__(self):
        super().__init__()
        self.baslik = 'PyQt5 Dersi'
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 400
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)
        self.gridOlustur()#grid görünümü oluşturma fonksiyonunu çağırırız.
        self.YatayDuzen()#yatay düzen oluşturma fonksiyonunu çağırırız.
        ekranArayuz = QVBoxLayout()
        ekranArayuz.addWidget(self.gridkumesi)
        ekranArayuz.addWidget(self.yatayduzen)
        self.setLayout(ekranArayuz)#yerleşim düzenini ana pencereye bağlar.
        self.show()

    def gridOlustur(self):
        self.gridkumesi = QGroupBox("Grid kutuları")#widget oluştururuz.
        arayuz = QGridLayout()#grid görünümü oluşturur.
        
        arayuz.addWidget(QPushButton("1"),0,0)#widgetları layouta ekleriz.
        arayuz.addWidget(QPushButton("2"),0,1)
        arayuz.addWidget(QPushButton("3"),0,2)                  
        arayuz.addWidget(QPushButton("4"),1,0)
        arayuz.addWidget(QPushButton("5"),1,1)
        arayuz.addWidget(QPushButton("6"),1,2)
        arayuz.addWidget(QPushButton("7"),2,0)  
        arayuz.addWidget(QPushButton("8"),2,1)
        arayuz.addWidget(QPushButton("9"),2,2)
        arayuz.addWidget(QPushButton("0"),3,1)
        arayuz.setColumnStretch(1,2)#1.sütunun genişliğini 2 katına çıkarır.
        arayuz.setRowStretch(1,2)#1.satırın yüksekliğini 2 katına çıkarır.
        self.gridkumesi.setLayout(arayuz)#gridi grup kutusuna bağlar.
    def YatayDuzen(self):
        self.yatayduzen = QGroupBox()
        arayuz2 = QHBoxLayout()#yatay bir düzen oluşturur.
        
        butonmavi = QPushButton("Mavi",self) #hangi pencereye bağlı olduğunu belirlemek için self parametresi verilir.
        butonmavi.clicked.connect(self.tikla_mavi)#butona tıklandığında tikla_mavi fonksiyonunu çağırır.
        arayuz2.addWidget(butonmavi)
        butonsari = QPushButton("Sarı",self) #hangi pencereye bağlı olduğunu belirlemek için self parametresi verilir.
        butonsari.clicked.connect(self.tikla_sari)#butona tıklandığında tikla_sari fonksiyonunu çağırır.
        arayuz2.addWidget(butonsari)
        butonKirmizi = QPushButton("Kırmızı",self) #hangi pencereye bağlı olduğunu belirlemek için self parametresi verilir.
        butonKirmizi.clicked.connect(self.tikla_kirmizi)#butona tıklandığında tikla_kirmizi fonksiyonunu çağırır.
        arayuz2.addWidget(butonKirmizi)
        
        self.yatayduzen.setLayout(arayuz2)#yatay düzeni grup kutusuna bağlar.
    def tikla_mavi(self):
        print("Mavi butona tıklandı")
    def tikla_sari(self):
        print("Sarı butona tıklandı")
    def tikla_kirmizi(self):
        print("Kırmızı butona tıklandı")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())