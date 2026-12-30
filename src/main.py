import sys

from PySide6.QtWidgets import QApplication

import playerGUI as PlayerGUI
import locale

locale.setlocale(locale.LC_NUMERIC, "C")
playerGUI = PlayerGUI.PlayerGUI()
playerGUI.show()
playerGUI.app.exec()


