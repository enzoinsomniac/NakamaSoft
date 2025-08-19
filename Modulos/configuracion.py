from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout

class Configuracion(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Configuración")
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel(""))
        self.setLayout(layout)