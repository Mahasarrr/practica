import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PyQt5.QtCore import Qt, QEvent
from podcl import Connect
from form_sot import Ui_Form

class Widget4(QWidget):
    def __init__(self, id_sotrudnika):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.connect=Connect()
        self.id_sotrudnika=id_sotrudnika
        self.inf()
        self.ui.exit.clicked.connect(self.vihod)

    def inf(self):
        self.connect.cur.execute('SELECT full_name, phone, email FROM sotrudniki WHERE id_sotrudnika=%s', (self.id_sotrudnika,))
        self.data=self.connect.cur.fetchone()
        full_name, phone, email=self.data
        self.ui.fio.setText(f'{full_name}')
        self.ui.phone.setText(f'{phone}')
        self.ui.email.setText(f'{email}')

    def vihod(self):
        QApplication.quit()