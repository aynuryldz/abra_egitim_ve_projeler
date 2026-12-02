import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

def ekran():
    app=QApplication(sys.argv)
    w = QWidget()
    w.setWindowTitle("PyQt5 8.ders")
    w.setGeometry(0,0,500,400)

    #ana ekran buton düzeni
    buton1 = QPushButton(w)
    buton1.setText("Bilgilendirme !")
    buton1.move(100,50)
    buton1.clicked.connect(bilgilendirme)
    w.show()
    sys.exit(app.exec_())

def bilgilendirme():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)    
    msg.setText("Bilgilendirme mesajıdır.")
    msg.setWindowTitle("Bilgilendirme Ekranı")
    msg.setInformativeText("Ek bilgilendirme kutusudur .")
    msg.setDetailedText("Detaylar bunlardır:\n1-Detay 1\n2-Detay 2\n3-Detay 3")
    msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
    msg.exec_()

if __name__=="__main__":
    ekran()