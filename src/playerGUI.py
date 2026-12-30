'''
Project: Youtube Music Player
    Description:
        Builds the GUI for the Youtube Music Player
    Author: dontfixyourpc
    Version: 0.1
    Date: 26/12/2026
'''

import sys, os

from mpv import MPV

from src import player as MusicPlayer
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow, QTextBrowser,
)
from PySide6 import uic
from PySide6.QtCore import (
    QCoreApplication,
    QFile, QIODevice
)


class PlayerGUI(QMainWindow):
    def __init__(self):
        os.environ['QT_IM_MODULE'] = 'compose'


    # Loading the ui file over QUiLoader
    def loadUi(self, uiFile):
        loader = QUiLoader()
        app = QApplication(sys.argv)
        window = loader.load(uiFile, None)
        window.show()
        app.exec_()

    def getSearchValue(self, uiFile):
        file = QFile(uiFile)
        file.open(QFile.ReadOnly)
        window = self.loadUi(self, uiFile)
        file.close()
        searchValue = window.findChild(QTextBrowser,"searchBar").text()
        # Note: Build in a check, if the value is not null
        return searchValue

    def playMusic(self):
        musicPlayer = MusicPlayer() # stopped right here
        url = musicPlayer.getUrl(self.getSearchValue())
        musicPlayer.playMusic()

