import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
class App(QMainWindow):
    sayac = 0

    def __init__(self, parent):
        super(App, self).__init__(parent=None)
        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)
        bar = self.menuBar()

        dosya = bar.addMenu("Dosya")
        dosya.addAction("Yeni Pencere")
        dosya.addAction("Pencereleri Büyüt")
        dosya.addAction("Pencereleri Küçült")
        dosya.triggered[QAction].connect(self.dosya_action)

    def dosya_action(self, a):
        print("Islem Yapildi")

        if a.text() == "Yeni Pencere":
            App.sayac += 1
            alt = QMdiSubWindow()
            alt.setWidget(QTextEdit())
            alt.setWindowTitle("AltPencere" + str(App.sayac))
            self.mdi.addSubWindow(alt)
            alt.show()

        elif a.text() == "Pencereleri Büyüt":
            self.mdi.tileSubWindows()
        elif a.text() == "Pencereleri Küçült":
            self.mdi.cascadeSubWindows()


if __name__ == '__main__':
    uygulama = QApplication(sys.argv)
    basla = App(None)
    basla.show()
    sys.exit(uygulama.exec_())