import sys

from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication

import playerGUI as PlayerGUI
import locale

locale.setlocale(locale.LC_NUMERIC, "C")
playerGUI = PlayerGUI.PlayerGUI()
ui = "MusicPlayer.ui"


if __name__ == "__main__":
    playerGUI.loadUi(ui)
