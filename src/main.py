import sys

import playerGUI as PlayerGUI
import locale

locale.setlocale(locale.LC_NUMERIC, "C")
#playerApp = PlayerGUI.app
playerGUI = PlayerGUI.PlayerGUI()
playerGUI.displayWindow()
sys.exit(playerGUI.app.exec_())