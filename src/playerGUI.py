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
        self.app = QApplication(sys.argv)
        self.window = QMainWindow()
        self.window.setWindowTitle("Youtube Music Player")
        self.window.setWindowIcon(QIcon(os.path.abspath('../assets/icon.png')))
        self.window.resize(800, 600)

        container = QWidget()
        layout = QVBoxLayout()
        container.setLayout(layout)
        searchbar = QLineEdit(placeholderText="Search...")
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)
        layout.addWidget(searchbar)
        self.window.setCentralWidget(container)





    # This method builds the GUI for the music player


