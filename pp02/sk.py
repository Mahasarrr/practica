import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PyQt5.QtCore import Qt, QEvent
from podcl import Connect
from form_sk import Ui_Form2

class Widget5(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form2()
        self.ui.setupUi(self)
        self.connect = Connect()
        self.tabob()
        self.ui.exit.clicked.connect(self.vihod)

    def tabob(self):
        self.connect.cur.execute('SELECT unical_nomer, naimenovanie, god_vipuska, id_mesta FROM oborudovanie '
                                 'JOIN tip ON oborudovanie.id_tipa = tip.id_tipa')
        headers = ['Уникальный номер', 'Тип', 'Год выпуска', 'Рабочее место']
        self.data = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data):
            for col, col_data in enumerate(row_data):
                item = QTableWidgetItem(str(col_data))
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.tableWidget.resizeColumnsToContents()
                if col == 0:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)

    def vihod(self):
        QApplication.quit()