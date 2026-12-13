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
        self.ui.pushButton_2.clicked.connect(self.mesto)
        self.ui.pushButton_3.clicked.connect(self.oborud)
        self.ui.exit.clicked.connect(self.vihod)

    def inf(self):
        self.connect.cur.execute('SELECT full_name, phone, email FROM sotrudniki WHERE id_sotrudnika=%s', (self.id_sotrudnika,))
        self.data=self.connect.cur.fetchone()
        full_name, phone, email=self.data
        self.ui.fio.setText(f'{full_name}')
        self.ui.phone.setText(f'{phone}')
        self.ui.email.setText(f'{email}')

    def mesto(self):
        self.connect.cur.execute('SELECT rm.id_mesta, number, uroven_dopuska FROM cabinets c JOIN rabochie_mesta rm ON rm.id_cabineta=c.id_cabineta JOIN attestacia_mest a ON a.id_mesta = rm.id_mesta WHERE rm.id_sotrudnika=%s', (self.id_sotrudnika,))
        headers=['Место', 'Кабинет', 'Аттестация места']
        self.data2=self.connect.cur.fetchall()
        self.ui.tableWidget_2.setRowCount(len(self.data2))
        self.ui.tableWidget_2.setColumnCount(len(headers))
        self.ui.tableWidget_2.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data2):
            for col, col_data in enumerate(row_data):
                item=QTableWidgetItem(str(col_data))
                self.ui.tableWidget_2.setItem(row, col, item)

    def oborud(self):
        self.connect.cur.execute('SELECT unical_nomer, naimenovanie, god_vipuska FROM oborudovanie o JOIN tip t ON t.id_tipa=o.id_tipa JOIN rabochie_mesta rm ON rm.id_mesta = o.id_mesta WHERE rm.id_sotrudnika=%s', (self.id_sotrudnika,))
        headers=['Уникальный номер', 'Тип', 'Год выпуска']
        self.data3 = self.connect.cur.fetchall()
        self.ui.tableWidget_2.setRowCount(len(self.data3))
        self.ui.tableWidget_2.setColumnCount(len(headers))
        self.ui.tableWidget_2.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data3):
            for col, col_data in enumerate(row_data):
                item = QTableWidgetItem(str(col_data))
                self.ui.tableWidget_2.setItem(row, col, item)

    def vihod(self):
        QApplication.quit()
