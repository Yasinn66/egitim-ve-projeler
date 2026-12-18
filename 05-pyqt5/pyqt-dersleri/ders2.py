import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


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

        
        self.test = QLineEdit()   # tek satırlı yazı yazma
        #           QTextEdit     birden fazla satırlı yaz yazma
        #           QPushButton   komut çağırma butonu
        #           QRadioButton  gruplu seçimlerde tek seçim butonu
        #           QCheckBox     seçimlerde onay kutusu
        #           QSpinBox      belli bir aralıktan veri seçme            [daha kesin değer]
        #           QscrollBar    ekrandaki içeriği kaydırma                |||||||||||||||||||
        #           QSlider       sürüklemeli ayar (ses,parlaklık vb.)      [daha yaklaşık değer]
        #           QMenuBar      menüler arası gezinme için (katogorik düzenleme)
        #           QStatusBar    bilgilendirme barı (yapılan işi gösteren)
        #           QToolBar      çok kullanılan eylemler için kısayol
        #           QListView     liste görünümü kullanmak için
        #           QPixMap       resim eklemek için kullanılır
        #           QDialog       dialog kutusu için
        #           QFrame        kenarlık ekler



def main():
    app = QApplication(sys.argv)
    ekran = window()
    ekran.show()
    sys.exit(app.exec_())


if __name__ =='__main__':
    main()