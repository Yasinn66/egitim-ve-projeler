import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


# def window():
#     app = QApplication(sys.argv)
#     w = QWidget()
#     yazi = QLabel(w)
#     yazi.setText("nabersin")
#     w.setGeometry(900,450,200,50)
#     yazi.move(50,20)
#     w.setWindowTitle("PyQt5 Deneme")
#     w.show()
#     sys.exit(app.exec_())


class window(QWidget):
    def __init__(self, parent = None):
        super(window,self).__init__(parent)
        self.resize(300,66)
        self.setWindowTitle("PyQt5 deneme2")
        self.yazi = QLabel(self)
        self.yazi.setText("Meraba")
        font = QFont()
        font.setFamily("Arial")
        font.setPointSize(22)
        self.yazi.setFont(font)
        self.yazi.move(100,17)

def main():
    app = QApplication(sys.argv)
    ekran = window()
    ekran.show()
    sys.exit(app.exec_())


if __name__ =='__main__':
    main()