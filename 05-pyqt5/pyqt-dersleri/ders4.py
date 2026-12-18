import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


def window():
    app = QApplication(sys.argv)
    ekran = QDialog()

    # buton 1 düzenlemesi
    b1 = QPushButton(ekran)
    b1.setText("evet")
    b1.move(50,20)
    b1.clicked.connect(b1_tiklandi)

    # buton 2 düzenlemesi
    b2 = QPushButton(ekran)
    b2.setText("hayır")
    b2.move(150,20)
    b2.clicked.connect(b2_tiklandi)

    # ekran düzenlemesi
    ekran.setGeometry(900,450,270,50)
    ekran.setWindowTitle("yoruldun mu?")
    ekran.show()
    sys.exit(app.exec_())


def b1_tiklandi():
    print("1. butona tıklandı.")

def b2_tiklandi():
    print("2. botuna tıklandı")



if __name__ == "__main__":
    window()
