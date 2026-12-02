import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import QGridLayout, QVBoxLayout, QDialog, QPushButton, QApplication, QWidget, QLineEdit, QInputDialog


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.baslik = "PyQt5 Dersleri"
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 300
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)
        self.SayiGirdisi()
        self.TercihGirdisi()
        self.YaziGirdisi()
        self.show()

    def SayiGirdisi(self):
        sayi, okBasildi = QInputDialog.getInt(self, "Bir Sayi Giriniz:", "Sayimiz: ", 20, 0, 100)# getInt metodu kullanıcıdan bir sayı girmesini ister. Parametreler: parent, başlık, label, başlangıç değeri, minimum değer, maksimum değer.#grafiksel bir pencereyle sayı alırız.
        #getınt metodu 2 değer içeren bir tuple döndürür. Birinci değer kullanıcı tarafından girilen sayıdır. İkinci değer ise kullanıcı ok butonuna basarsa True, iptal butonuna basarsa False döndürür.işlem onayını tutat yani.
        if okBasildi:#oka basıldıysa sayı yazdırılır.
            print(sayi)

    def TercihGirdisi(self):
        icerik = ("mavi", "sarı", "kırmızı")#kullanıcıya seçim yaptırmak için bir tuple oluştururuz.
        tercih, okBasildi = QInputDialog.getItem(self, "Bir Tercih Yapınız:", "Tercihiniz: ", icerik, 0, False)
        if okBasildi:
            print(tercih + " tercih edildi.")
            
    def YaziGirdisi(self):
        yazi, okBasildi = QInputDialog.getText(self, "Metin Girme:", "Adınızı Giriniz: ", QLineEdit.Normal, "Başlangıç yazısı")#QLineEdit.Normal parametresi normal bir yazı alanı oluşturur. Başlangıç yazısı ise yazı alanında başlangıçta görünen yazıdır.
        if okBasildi:
            print(yazi)
if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())