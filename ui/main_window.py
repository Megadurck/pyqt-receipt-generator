from PyQt6.QtWidgets import (
    QMainWindow, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QDateEdit
)
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QPixmap

from services.rules_service import calcular_valor, obter_mascara_placa
from services.pdf_service import gerar_pdf_recibo
from services.storage_service import salvar_recibo
from config import VALOR_ECV

from pathlib import Path
import os

from utils.path_utils import resource_path


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Recibo - Carcheck Vistoria")
        self.setFixedSize(800, 600)

        # ---------------- ESTILO ----------------
        self.setStyleSheet("""
            QMainWindow { background-color: #f2f2f2; }

            QLabel {
                color: #333333;
                font-size: 13px;
                font-weight: bold;
            }

            QLineEdit, QComboBox, QDateEdit {
                background-color: #ffffff;
                color: #333333;
                border: 2px solid #b00000;
                border-radius: 6px;
                padding: 4px;
            }

            QComboBox QAbstractItemView {
                background-color: #ffffff;
                color: #333333;
                selection-background-color: #b00000;
            }

            QPushButton {
                background-color: #b00000;
                color: #ffffff;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover { background-color: #d00000; }
        """)

        # ---------------- POSIÇÕES BASE ----------------
        label_x = 200
        input_x = 360
        largura_label = 150
        largura_input = 260

        # ---------------- LOGO ----------------
        self.logo_label = QLabel(self)
        pixmap = QPixmap(resource_path("assets/logo.png"))
        pixmap = pixmap.scaled(
            400, 100,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self.logo_label.setPixmap(pixmap)
        self.logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.logo_label.setGeometry(200, 20, 400, 120)

        y = 160

        # ---------------- CAMPOS ----------------
        self.label_nome = QLabel("Nome do Cliente:", self)
        self.label_nome.setFixedWidth(largura_label)
        self.label_nome.move(label_x, y)

        self.input_nome = QLineEdit(self)
        self.input_nome.move(input_x, y)
        self.input_nome.resize(largura_input, 28)
        y += 40

        self.label_tipo_placa = QLabel("Tipo de Placa:", self)
        self.label_tipo_placa.setFixedWidth(largura_label)
        self.label_tipo_placa.move(label_x, y)

        self.combo_tipo_placa = QComboBox(self)
        self.combo_tipo_placa.addItems(["Normal", "Mercosul"])
        self.combo_tipo_placa.move(input_x, y)
        self.combo_tipo_placa.resize(160, 28)
        self.combo_tipo_placa.currentTextChanged.connect(self.ajustar_mascara_placa)
        y += 40

        self.label_placa = QLabel("Placa do Veículo:", self)
        self.label_placa.setFixedWidth(largura_label)
        self.label_placa.move(label_x, y)

        self.input_placa = QLineEdit(self)
        self.input_placa.move(input_x, y)
        self.input_placa.resize(160, 28)
        self.ajustar_mascara_placa(self.combo_tipo_placa.currentText())
        y += 40

        self.label_tipo = QLabel("Tipo de Vistoria:", self)
        self.label_tipo.setFixedWidth(largura_label)
        self.label_tipo.move(label_x, y)

        self.combo_tipo = QComboBox(self)
        self.combo_tipo.addItems(["ECV", "Cautelar"])
        self.combo_tipo.move(input_x, y)
        self.combo_tipo.resize(160, 28)
        self.combo_tipo.currentTextChanged.connect(self.atualizar_valor_editavel)
        y += 40

        self.label_valor = QLabel("Valor:", self)
        self.label_valor.setFixedWidth(largura_label)
        self.label_valor.move(label_x, y)

        self.input_valor = QLineEdit(self)
        self.input_valor.move(input_x, y)
        self.input_valor.resize(160, 28)
        y += 40

        self.label_data = QLabel("Data:", self)
        self.label_data.setFixedWidth(largura_label)
        self.label_data.move(label_x, y)

        self.input_data = QDateEdit(self)
        self.input_data.setDate(QDate.currentDate())
        self.input_data.setCalendarPopup(True)
        self.input_data.move(input_x, y)
        self.input_data.resize(160, 28)
        y += 60

        # ---------------- BOTÕES ----------------
        self.btn_pdf = QPushButton("Gerar PDF", self)
        self.btn_pdf.setFixedSize(170, 42)
        self.btn_pdf.move(260, y)
        self.btn_pdf.clicked.connect(self.gerar_pdf)

        self.btn_imprimir = QPushButton("Imprimir", self)
        self.btn_imprimir.setFixedSize(170, 42)
        self.btn_imprimir.move(450, y)
        self.btn_imprimir.clicked.connect(self.imprimir)

        self.atualizar_valor_editavel(self.combo_tipo.currentText())

    # ---------------- MÉTODOS AUXILIARES ----------------

    def _coletar_dados(self):
        nome = self.input_nome.text().strip().title()
        placa = self.input_placa.text().strip().upper()
        tipo = self.combo_tipo.currentText()
        valor = calcular_valor(tipo, self.input_valor.text())
        data_pdf = self.input_data.date().toString("dd/MM/yyyy")
        data_json = self.input_data.date().toString("yyyy-MM-dd")
        return nome, placa, tipo, valor, data_pdf, data_json

    def _caminho_pdf(self, nome):
        return Path.home() / "Downloads" / f"recibo_{nome.replace(' ', '_')}.pdf"

    # ---------------- FUNÇÕES ORIGINAIS ----------------

    def ajustar_mascara_placa(self, tipo):
        self.input_placa.clear()
        self.input_placa.setInputMask(obter_mascara_placa(tipo))
        self.input_placa.setCursorPosition(0)

    def atualizar_valor_editavel(self, tipo):
        if tipo == "ECV":
            self.input_valor.setText(f"{VALOR_ECV:.2f}")
        else:
            self.input_valor.clear()

    def gerar_pdf(self):
        try:
            nome, placa, tipo, valor, data_pdf, data_json = self._coletar_dados()
            caminho = self._caminho_pdf(nome)

            gerar_pdf_recibo(nome, placa, tipo, valor, data_pdf, caminho=str(caminho))
            salvar_recibo(nome, placa, tipo, valor, data_json)

            QMessageBox.information(self, "PDF gerado", f"PDF criado com sucesso em:\n{caminho}")

        except Exception as e:
            QMessageBox.critical(self, "Erro ao gerar PDF", str(e))

    def imprimir(self):
        try:
            nome, placa, tipo, valor, data_pdf, data_json = self._coletar_dados()
            caminho = self._caminho_pdf(nome)

            gerar_pdf_recibo(nome, placa, tipo, valor, data_pdf, caminho=str(caminho))
            salvar_recibo(nome, placa, tipo, valor, data_json)

            os.startfile(str(caminho))

        except Exception as e:
            QMessageBox.critical(self, "Erro ao imprimir", str(e))
