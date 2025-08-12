import os
import shutil
from PySide6.QtWidgets import *
from PySide6.QtGui import QIcon
from ui_main import Ui_MainWindow
import sys
import icon_rc

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        self.setWindowTitle("Pytax - Organizador de Arquivos")
        appIcon = QIcon(":/icon/blue-folder-horizontal.png")
        self.setWindowIcon(appIcon)
        
        self.btn_open.clicked.connect(self.open_path)
        
        self.pushButton_2.clicked.connect(self.organizer)


    def open_path(self):
        self.path = QFileDialog.getExistingDirectory(self,str("Pasta com arquivos"),
                                                     "/home",QFileDialog.ShowDirsOnly | QFileDialog.DontResolveSymlinks)

        self.txt_path.setText(self.path)
        self.path = str(self.path)
        
    def organizer(self):
        
        #path = self.txt_path.text()
        path = self.path
        
        files = os.listdir(path)
        
        for file in files:
            filename, extension = os.path.splitext(file)
            extension = extension[1:]
            
            if os.path.exists(path + '/' + extension):
                shutil.move(path + '/' + file, path + '/' + extension + '/' + file)
            else:
                os.makedirs(path + '/' + extension)
                shutil.move(path + '/' + file, path + '/' + extension)
        
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText("Arquivos organizados com sucesso")
        msg.exec()
        

if __name__=="__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()
    