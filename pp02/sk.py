import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QInputDialog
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
        self.ui.tableWidget.installEventFilter(self)
        self.ui.add.clicked.connect(self.add)
        self.ui.izm.clicked.connect(self.izm)
        self.ui.spisat.clicked.connect(self.spisat)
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

    def add(self):
        row = self.ui.tableWidget.rowCount()
        self.ui.tableWidget.insertRow(row)
        for col in range(4):
            self.ui.tableWidget.setItem(row, col, QTableWidgetItem(''))
        self.ui.tableWidget.setCurrentCell(row, 0)

    def eventFilter(self, obj, event):
        if obj==self.ui.tableWidget and event.type()==QEvent.KeyPress:
            if event.key()==Qt.Key_Return or event.key()==Qt.Key_Enter:
                self.saveob()
                return True
        return super().eventFilter(obj, event)

    def saveob(self):
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            return
        nomer = self.ui.tableWidget.item(row, 0).text()
        tip = self.ui.tableWidget.item(row, 1).text()
        god = self.ui.tableWidget.item(row, 2).text()
        mesto = self.ui.tableWidget.item(row, 3).text() or None
        if not nomer or not tip or not god:
            QMessageBox.warning(self, 'Ошибка', 'Заполните номер, тип и год выпуска')
            return
        self.connect.cur.execute("SELECT * from oborudovanie where unical_nomer=%s", (nomer,))
        if self.connect.cur.fetchone():
            return
        self.connect.cur.execute("SELECT id_tipa FROM tip WHERE naimenovanie=%s", (tip,))
        tip_row = self.connect.cur.fetchone()
        if tip_row is None:
            QMessageBox.warning(self, 'Ошибка', 'Такого типа оборудования нет')
            return
        self.connect.cur.execute(
            "INSERT INTO oborudovanie (unical_nomer, id_tipa, god_vipuska, id_mesta) "
            "VALUES (%s, %s, %s, %s)", (nomer, tip_row[0], god, mesto))
        self.connect.con.commit()
        QMessageBox.information(self, 'Сообщение', 'Запись добавлена')
        self.tabob()

    def izm(self):
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите строку')
            return
        nomer = self.ui.tableWidget.item(row, 0).text()
        tip = self.ui.tableWidget.item(row, 1).text()
        god = self.ui.tableWidget.item(row, 2).text()
        mesto = self.ui.tableWidget.item(row, 3).text() or None
        try:
            self.connect.cur.execute("SELECT id_tipa FROM tip WHERE naimenovanie=%s", (tip,))
            tip_row = self.connect.cur.fetchone()
            if tip_row is None:
                QMessageBox.warning(self, 'Ошибка', 'Такого типа оборудования нет')
                return
            self.connect.cur.execute("SELECT * from oborudovanie where unical_nomer=%s", (nomer,))
            if self.connect.cur.fetchone():
                self.connect.cur.execute(
                    "UPDATE oborudovanie SET id_tipa=%s, god_vipuska=%s, id_mesta=%s "
                    "WHERE unical_nomer=%s", (tip_row[0], god, mesto, nomer))
                self.connect.con.commit()
                QMessageBox.information(self, 'Сообщение', 'Запись обновлена')
                self.tabob()
        except:
            QMessageBox.warning(self, 'Ошибка')

    def spisat(self):
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите строку')
            return
        nomer = self.ui.tableWidget.item(row, 0).text()
        prichina, ok = QInputDialog.getText(self, 'Списания', 'Причина списания:')
        if not ok or not prichina:
            return
        self.connect.cur.execute("CALL spisanie_oborudovaniya(%s, %s)", (nomer, prichina))
        self.connect.con.commit()
        QMessageBox.information(self, 'Сообщение', 'Оборудование списано')
        self.tabob()

    def vihod(self):
        QApplication.quit()
