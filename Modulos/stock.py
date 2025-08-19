from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout

class Stock(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Stock")
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel(""))
        self.setLayout(layout)