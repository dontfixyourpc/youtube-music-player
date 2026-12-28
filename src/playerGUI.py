'''
Project: Youtube Music Player
    Description:
        Builds the GUI for the Youtube Music Player
    Author: dontfixyourpc
    Version: 0.1
    Date: 26/12/2026
'''

import sys, os
#import player as Player
#from PySide6.QtWidgets import QMainWindow, QApplication
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QWidget,
    QLineEdit
)


class PlayerGUI(QMainWindow):

    def __init__(self):
        #self.player = Player.Player()
        super().__init__()
        os.environ['QT_IM_MODULE'] = 'compose'
        self.app = QApplication(sys.argv)
        self.window = QMainWindow()
        self.window.setWindowTitle("Youtube Music Player")
        self.window.resize(800, 600)

        self.searchbar = QLineEdit(placeholderText="Search...")
        self.container = QWidget()
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.searchbar)
        self.container.setLayout(self.layout)
        self.setCentralWidget(self.container)

    def displayWindow(self):
        self.window.show()
    # This method builds the GUI for the music player


