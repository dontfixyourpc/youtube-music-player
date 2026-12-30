'''
Project: Youtube Music Player
    Description:
        Builds the GUI for the Youtube Music Player
    Author: dontfixyourpc
    Version: 0.1
    Date: 26/12/2026
'''

import sys, os

from PySide6.QtGui import QIcon
from PySide6.QtUiTools import QUiLoader
#import player as Player
#from PySide6.QtWidgets import QMainWindow, QApplication
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QWidget,
    QLineEdit, QSpacerItem, QSizePolicy,
)


class PlayerGUI(QMainWindow):
    def __init__(self):
        os.environ['QT_IM_MODULE'] = 'compose'


    def loadUi(self, uiFile):
        loader = QUiLoader()
        app = QApplication(sys.argv)
        window = loader.load(uiFile, None)
        window.show()
        app.exec_()





    # This method builds the GUI for the music player


