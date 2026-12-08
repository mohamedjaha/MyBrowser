import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from browser.main_window import MainWindow


app = QApplication(sys.argv)

# Charger le fichier QSS
style_path = Path(__file__).parent / "browser" / "style.qss"

with open(style_path, "r", encoding="utf-8") as file:
    app.setStyleSheet(file.read())

# Lancer le navigateur
window = MainWindow()
window.show()

sys.exit(app.exec())