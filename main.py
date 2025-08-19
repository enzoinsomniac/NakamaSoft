import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox,
    QMainWindow, QHBoxLayout, QFrame, QStackedWidget
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from Modulos.ventas import Ventas
from Modulos.compras import Compras
from Modulos.configuracion import Configuracion
from Modulos.finanzas import Finanzas
from Modulos.stock import Stock
from Modulos.stock import Stock
from models import Usuario

# Crear tablas si no existen
from database import engine
from models import Base
Base.metadata.create_all(bind=engine)


usuarios = {
    "admin": "1234",
    "juli": "abcd"
}

# ------------------ LOGIN ------------------
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('AppSoft')
        self.resize(878, 575)
        self.setStyleSheet("background-color: #222831; color: white;")

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Título
        titulo = QLabel("Iniciar Sesión")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        titulo.setStyleSheet("color: #FFD369;")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(titulo)

        # Campo Usuario
        self.usuario_input = QLineEdit()
        self.usuario_input.setPlaceholderText("Usuario")
        self.usuario_input.setFont(QFont("Arial", 12))
        self.usuario_input.setFixedWidth(300)
        self.usuario_input.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 2px solid #FFD369;
                border-radius: 8px;
                background-color: #393E46;
                color: white;
            }
        """)
        layout.addWidget(self.usuario_input, alignment=Qt.AlignmentFlag.AlignCenter)

        # Campo Contraseña
        self.contra_input = QLineEdit()
        self.contra_input.setPlaceholderText("Contraseña")
        self.contra_input.setFont(QFont("Arial", 12))
        self.contra_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.contra_input.setFixedWidth(300)
        self.contra_input.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 2px solid #FFD369;
                border-radius: 8px;
                background-color: #393E46;
                color: white;
            }
        """)
        layout.addWidget(self.contra_input, alignment=Qt.AlignmentFlag.AlignCenter)

        # Botón Iniciar Sesión
        boton = QPushButton("Iniciar sesión")
        boton.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        boton.setStyleSheet("""
            QPushButton {
                background-color: #FFD369;
                color: black;
                border-radius: 10px;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #F6C90E;
            }
        """)
        boton.clicked.connect(self.verificar_login)
        layout.addWidget(boton, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

    def verificar_login(self):
        usuario = self.usuario_input.text().strip()
        contrasena = self.contra_input.text().strip()

        if usuario in usuarios and usuarios[usuario] == contrasena:
            QMessageBox.information(self, "Login correcto", f"¡Bienvenido, {usuario}!")
            self.abrir_sistema()
        else:
            QMessageBox.critical(self, "Error", "Usuario o contraseña incorrectos")

    def abrir_sistema(self):
        self.hide()
        self.sistema = SistemaPrincipal(self)  # Pasamos la referencia a la ventana de login
        self.sistema.show()

# ------------------ SISTEMA PRINCIPAL ------------------
class SistemaPrincipal(QMainWindow):
    def __init__(self, ventana_login):
        super().__init__()
        self.ventana_login = ventana_login
        self.setWindowTitle("Sistema - AppSoft")
        self.resize(1200, 800)

        # Contenedor principal
        main_widget = QWidget()
        main_layout = QHBoxLayout(main_widget)

        # -------- MENÚ LATERAL --------
        self.menu_lateral = QFrame()
        self.menu_lateral.setStyleSheet("background-color: #222831; color: white;")
        menu_layout = QVBoxLayout(self.menu_lateral)

        # Lista de módulos
        self.modulos = [
            ("Ventas", Ventas),
            ("Compras", Compras),
            ("Stock", Stock),
            ("Finanzas", Finanzas),
            ("Configuración", Configuracion)
        ]

        self.stack = QStackedWidget()
        for nombre, clase in self.modulos:
            self.stack.addWidget(clase())

        # Botones de módulos
        for i, (nombre, _) in enumerate(self.modulos):
            btn = QPushButton(nombre)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: white;
                    padding: 10px;
                    text-align: left;
                }
                QPushButton:hover {
                    background-color: #FFD369;
                    color: black;
                }
            """)
            btn.clicked.connect(lambda _, index=i: self.stack.setCurrentIndex(index))
            menu_layout.addWidget(btn)

        # Botón Cerrar Sesión
        btn_logout = QPushButton("Cerrar sesión")
        btn_logout.setStyleSheet("""
            QPushButton {
                background-color: #FF4C4C;
                color: white;
                padding: 10px;
                text-align: center;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #D63434;
            }
        """)
        btn_logout.clicked.connect(self.cerrar_sesion)
        menu_layout.addWidget(btn_logout)

        menu_layout.addStretch()

        # -------- BOTÓN HAMBURGUESA --------
        self.btn_hamburguesa = QPushButton("☰")
        self.btn_hamburguesa.setFixedSize(40, 40)
        self.btn_hamburguesa.setStyleSheet("""
            QPushButton {
                background-color: #FFD369;
                border: none;
                font-size: 18px;
            }
            QPushButton:hover {
                background-color: #F6C90E;
            }
        """)
        self.btn_hamburguesa.clicked.connect(self.toggle_menu)

        # -------- PARTE DERECHA --------
        derecha_layout = QVBoxLayout()
        derecha_layout.addWidget(self.btn_hamburguesa, alignment=Qt.AlignmentFlag.AlignLeft)
        derecha_layout.addWidget(self.stack)

        derecha_widget = QWidget()
        derecha_widget.setLayout(derecha_layout)

        # Layout principal
        main_layout.addWidget(self.menu_lateral, 1)
        main_layout.addWidget(derecha_widget, 4)

        self.setCentralWidget(main_widget)

    def cerrar_sesion(self):
        self.close()
        self.ventana_login.show()

    def toggle_menu(self):
        if self.menu_lateral.isVisible():
            self.menu_lateral.hide()
        else:
            self.menu_lateral.show()

# ------------------ EJECUCIÓN ------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MainWindow()
    ventana.show()
    sys.exit(app.exec())