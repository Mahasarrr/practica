import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QInputDialog
from PyQt5.QtCore import Qt, QEvent
from podcl import Connect
from form_ruc import Ui_Widget3

class Widget3(QWidget):
    def __init__(self, id_terrotorii):
        super().__init__()
        self.ui = Ui_Widget3()
        self.ui.setupUi(self)
        self.connect=Connect()
        self.id_terrotorii = id_terrotorii
        self.ui.pushButton_5.clicked.connect(self.vihod)
        self.ui.pushButton.clicked.connect(self.proekti)
        self.ui.pushButton_2.clicked.connect(self.zdania)
        self.ui.pushButton_3.clicked.connect(self.sotrudniki)
        self.ui.pushButton_4.clicked.connect(self.mesta)

    def proekti(self):
        self.connect.cur.execute('SELECT nazvanie, opisanie FROM temi_proektov')
        headers=['Название', 'Описание']
        self.data=self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data):
            for col, col_data in enumerate(row_data):
                item=QTableWidgetItem(str(col_data))
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.tableWidget.resizeColumnsToContents()

    def zdania(self):
        self.connect.cur.execute('SELECT nomer, number, korpus, etazh FROM zdania z '
                                 'JOIN cabinets c ON c.id_zdania=z.id_zdania '
                                 'WHERE z.id_terrotorii=%s', (self.id_terrotorii,))
        headers=['Номер здания', 'Кабинет', 'Корпус', 'Этаж']
        self.data2=self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data2))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data2):
            for col, col_data in enumerate(row_data):
                item=QTableWidgetItem(str(col_data))
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.tableWidget.resizeColumnsToContents()

    def sotrudniki(self):
        self.connect.cur.execute('SELECT full_name, phone, email, number, id_mesta FROM zdania z '
                                 'JOIN cabinets c ON c.id_zdania=z.id_zdania '
                                 'JOIN rabochie_mesta rm ON rm.id_cabineta=c.id_cabineta '
                                 'JOIN sotrudniki s ON s.id_sotrudnika=rm.id_sotrudnika '
                                 'WHERE z.id_terrotorii=%s', (self.id_terrotorii,))
        headers=['ФИО', 'Телефон', 'Почта', 'Кабинет', 'Рабочее место']
        self.data3 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data3))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data3):
            for col, col_data in enumerate(row_data):
                item = QTableWidgetItem(str(col_data))
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.tableWidget.resizeColumnsToContents()

    def mesta(self):
        self.connect.cur.execute("SELECT rm.id_mesta, string_agg(naimenovanie, ', '), uroven_dopuska FROM zdania z "
                                                                                  "JOIN cabinets c ON c.id_zdania = z.id_zdania "
                                                                                  "JOIN rabochie_mesta rm ON rm.id_cabineta=c.id_cabineta "
                                                                                  "LEFT JOIN oborudovanie o ON o.id_mesta = rm.id_mesta "
                                                                                  "LEFT JOIN tip t ON t.id_tipa = o.id_tipa "
                                                                                  "JOIN attestacia_mest a ON a.id_mesta = rm.id_mesta "
                                                                                  "WHERE z.id_terrotorii=%s GROUP BY rm.id_mesta, uroven_dopuska", (self.id_terrotorii,))
        headers=['Рабочее место', 'Закрепленное оборудование', 'Уровень допуска']
        self.data4 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data4))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data4):
            for col, col_data in enumerate(row_data):
                item = QTableWidgetItem(str(col_data))
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.tableWidget.resizeColumnsToContents()

    def vihod(self):
        QApplication.quit()

