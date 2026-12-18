import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import QMainWindow,QApplication,QWidget,QAction

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.baslik = "tren yolu"
        self.sol = 10
        self.ust = 10
        self.en = 640
        self.boy = 410
        self.arayuz()


    def arayuz(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol,self.ust,self.en,self.boy)

        anaMenu = self.menuBar()
        fileMenu = anaMenu.addMenu("File")
        editMenu = anaMenu.addMenu("Edit")
        newProject = fileMenu.addMenu("New")
        saveProject = fileMenu.addMenu("Save")
        self.show()

if __name__ == "__main__":
    app =QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
