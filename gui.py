import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("MaskMe")
window.resize(800, 500)

label = QLabel("Welcome to MaskMe!")
label.setStyleSheet("""
    font-size: 24px;
    color: white;
    background-color: #1e1e1e;
    padding: 20px;
""")

window.setCentralWidget(label)
window.show()

sys.exit(app.exec())