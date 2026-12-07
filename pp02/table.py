import sys

from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QInputDialog
from PyQt5.QtCore import Qt, QEvent
from podcl import Connect
from form2 import Ui_Widget2

class Widget2(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Widget2()
        self.ui.setupUi(self)
        self.connect=Connect()
        self.table = "oborudovanie"
        self.insert()
        self.sort = Qt.AscendingOrder
        self.sort_spis = Qt.AscendingOrder
        self.ui.tableWidget.installEventFilter(self)
        self.ui.tableWidget.horizontalHeader().sectionClicked.connect(self.sortirovka)
        self.ui.tabspis.clicked.connect(self.tabspis)
        self.ui.tabmesta.clicked.connect(self.tabmesta)
        self.ui.tabob.clicked.connect(self.tabob)
        self.ui.zap2.clicked.connect(self.zap2)
        self.ui.zap3.clicked.connect(self.zap3)
        self.ui.add.clicked.connect(self.add)
        self.ui.izm.clicked.connect(self.izm)
        self.ui.spisat.clicked.connect(self.spisat)
        self.ui.users.clicked.connect(self.users)
        self.ui.exit.clicked.connect(self.vihod)

    def insert(self):
        self.table = "oborudovanie"
        self.connect.cur.execute('SELECT * FROM public.oborudovanie')
        headers = [desc[0] for desc in self.connect.cur.description]
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        self.data=self.connect.cur.fetchall()
        self.ui.spisat.setEnabled(True)
        self.ui.add.setEnabled(True)
        self.ui.izm.setEnabled(True)
        self.ui.tableWidget.setRowCount(len(self.data))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data):
            for col_num, cell_data in enumerate(row_data):
                item=QTableWidgetItem(str(cell_data))
                self.ui.tableWidget.setItem(row, col_num, item)
                self.ui.tabob.setEnabled(False)
                self.ui.zap2.setEnabled(True)
                self.ui.zap3.setEnabled(True)
                if col_num == 0:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.ui.tableWidget.setItem(row, col_num, item)

    def tabob(self):
        self.insert()
        self.ui.tabspis.setEnabled(True)
        self.ui.tabmesta.setEnabled(True)
        self.ui.spisat.setEnabled(True)

    def tabspis(self):
        self.table = "spisannoe"
        self.connect.cur.execute('SELECT * from spisannoe_oborudovanie')
        headers2 = [desc[0] for desc in self.connect.cur.description]
        self.ui.tableWidget.setHorizontalHeaderLabels(headers2)
        self.data2 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data2))
        self.ui.tableWidget.setColumnCount(len(headers2))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers2)
        for row2_num, row2_data in enumerate(self.data2):
            for col2_num, cell2_data in enumerate(row2_data):
                item = QTableWidgetItem(str(cell2_data))
                self.ui.tableWidget.setItem(row2_num, col2_num, item)
                self.ui.tabob.setEnabled(True)
                self.ui.tabmesta.setEnabled(True)
                self.ui.tabspis.setEnabled(False)
                self.ui.spisat.setEnabled(False)
                self.ui.add.setEnabled(False)
                self.ui.izm.setEnabled(False)
                self.ui.zap2.setEnabled(True)
                self.ui.zap3.setEnabled(True)

    def tabmesta(self):
        self.table = "rabochie_mesta"
        self.connect.cur.execute('SELECT * from rabochie_mesta')
        headers3 = [desc[0] for desc in self.connect.cur.description]
        self.ui.tableWidget.setHorizontalHeaderLabels(headers3)
        self.data3 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data3))
        self.ui.tableWidget.setColumnCount(len(headers3))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers3)
        for row3_num, row3_data in enumerate(self.data3):
            for col3_num, cell3_data in enumerate(row3_data):
                item = QTableWidgetItem(str(cell3_data))
                self.ui.tableWidget.setItem(row3_num, col3_num, item)
                self.ui.tabob.setEnabled(True)
                self.ui.tabspis.setEnabled(True)
                self.ui.tabmesta.setEnabled(False)
                self.ui.spisat.setEnabled(False)
                if col3_num == 0:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.ui.tableWidget.setItem(row3_num, col3_num, item)
                    self.ui.add.setEnabled(True)
                    self.ui.izm.setEnabled(True)
                    self.ui.zap2.setEnabled(True)
                    self.ui.zap3.setEnabled(True)

    def zap2(self):
        self.connect.cur.execute('SELECT sotrudniki.full_name AS "Сотрудник", COUNT(oborudovanie.unical_nomer) AS "Количество закрепленных устройств" FROM sotrudniki JOIN rabochie_mesta ON sotrudniki.id_sotrudnika = rabochie_mesta.id_sotrudnika JOIN oborudovanie ON rabochie_mesta.id_mesta = oborudovanie.id_mesta GROUP BY sotrudniki.full_name HAVING COUNT(oborudovanie.unical_nomer) > 3 ORDER BY "Количество закрепленных устройств" DESC')
        headers4 = [desc[0] for desc in self.connect.cur.description]
        self.data4 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data4))
        self.ui.tableWidget.setColumnCount(len(headers4))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers4)
        for row4_num, row4_data in enumerate(self.data4):
            for col4_num, cell4_data in enumerate(row4_data):
                item = QTableWidgetItem(str(cell4_data))
                self.ui.tableWidget.setItem(row4_num, col4_num, item)
                self.ui.spisat.setEnabled(False)
                self.ui.add.setEnabled(False)
                self.ui.izm.setEnabled(False)
                self.ui.zap2.setEnabled(False)
                self.ui.zap3.setEnabled(True)
                self.ui.tabob.setEnabled(True)
                self.ui.tabspis.setEnabled(True)
                self.ui.tabmesta.setEnabled(True)
                self.ui.tableWidget.resizeColumnsToContents()

    def zap3(self):
        self.connect.cur.execute('SELECT oborudovanie.unical_nomer AS "Уникальный номер", tip.naimenovanie AS "Тип оборудования" FROM oborudovanie JOIN tip ON oborudovanie.id_tipa = tip.id_tipa WHERE oborudovanie.id_mesta IS NULL')
        headers5 = [desc[0] for desc in self.connect.cur.description]
        self.data5 = self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data5))
        self.ui.tableWidget.setColumnCount(len(headers5))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers5)
        for row5_num, row5_data in enumerate(self.data5):
            for col5_num, cell5_data in enumerate(row5_data):
                item = QTableWidgetItem(str(cell5_data))
                self.ui.tableWidget.setItem(row5_num, col5_num, item)
                self.ui.spisat.setEnabled(False)
                self.ui.add.setEnabled(False)
                self.ui.izm.setEnabled(False)
                self.ui.zap2.setEnabled(True)
                self.ui.zap3.setEnabled(False)
                self.ui.tabob.setEnabled(True)
                self.ui.tabspis.setEnabled(True)
                self.ui.tabmesta.setEnabled(True)

    def add(self):
        row = self.ui.tableWidget.rowCount()
        self.ui.tableWidget.insertRow(row)

    def izm(self):
        if self.table=='oborudovanie':
            row=self.ui.tableWidget.currentRow()
            nomer=self.ui.tableWidget.item(row, 0).text()
            tip=self.ui.tableWidget.item(row, 1).text()
            god=self.ui.tableWidget.item(row, 2).text()
            mesto=self.ui.tableWidget.item(row, 3).text()
            self.connect.cur.execute(f"SELECT * from oborudovanie where unical_nomer='{nomer}'")
            str=self.connect.cur.fetchone()
            if str:
                self.connect.cur.execute(f"UPDATE oborudovanie set id_tipa='{tip}', god_vipuska='{god}', id_mesta='{mesto}' where unical_nomer='{nomer}'")
                self.connect.con.commit()
                QMessageBox.information(self, 'Сообщение', 'Запись обновлена')
                self.insert()
        elif self.table == 'rabochie_mesta':
            self.izm_mesta()
        elif self.table == 'users':
            self.izm_users()

    def izm_mesta(self):
        row = self.ui.tableWidget.currentRow()
        id_mesta=self.ui.tableWidget.item(row, 0).text()
        id_cabineta=self.ui.tableWidget.item(row, 1).text()
        id_sotrudnika=self.ui.tableWidget.item(row, 2).text()
        self.connect.cur.execute(f"SELECT * from rabochie_mesta where id_mesta='{id_mesta}'")
        str2=self.connect.cur.fetchone()
        if str2:
            self.connect.cur.execute(f"UPDATE rabochie_mesta set id_cabineta='{id_cabineta}', id_sotrudnika='{id_sotrudnika}' where id_mesta='{id_mesta}'")
            self.connect.con.commit()
            QMessageBox.information(self, 'Сообщение', 'Запись обновлена')
            self.tabmesta()

    def izm_users(self):
        row=self.ui.tableWidget.currentRow()
        login=self.ui.tableWidget.item(row, 0).text()
        rol=self.ui.tableWidget.item(row, 1).text()
        id_terrotorii=self.ui.tableWidget.item(row, 2).text() or None
        id_sotrudnika=self.ui.tableWidget.item(row, 3).text() or None
        self.connect.cur.execute(f"SELECT * from users where login='{login}'")
        str3=self.connect.cur.fetchone()
        if str3:
            self.connect.cur.execute(f"UPDATE users set rol='{rol}', id_terrotorii={id_terrotorii or 'NULL'}, id_sotrudnika={id_sotrudnika or 'NULL'} where login='{login}'")
            self.connect.con.commit()
            QMessageBox.information(self, 'Сообщение', 'Запись обновлена')
            self.users()

    def eventFilter(self, obj, event):
        if obj == self.ui.tableWidget and event.type() == QEvent.KeyPress:
            if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
                if self.table == 'oborudovanie':
                    self.saveob()
                elif self.table == 'rabochie_mesta':
                    self.savemest()
                elif self.table == 'users':
                    self.izm_users()
                return True
        return super().eventFilter(obj, event)

    def saveob(self):
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            return
        if self.ui.tableWidget.item(row, 0) is None:
            return
        for col in range(4):
            if self.ui.tableWidget.item(row, col) is None:
                QMessageBox.warning(
                    self,
                    "Ошибка",
                    "Заполните все поля"
                )
                return
        nomer = self.ui.tableWidget.item(row, 0).text()
        tip = self.ui.tableWidget.item(row, 1).text()
        god = self.ui.tableWidget.item(row, 2).text()
        mesto = self.ui.tableWidget.item(row, 3).text()
        self.connect.cur.execute(f"SELECT * from oborudovanie where unical_nomer='{nomer}'")
        if not self.connect.cur.fetchone():
            self.connect.cur.execute(f"INSERT INTO oborudovanie (unical_nomer, id_tipa, god_vipuska, id_mesta) VALUES ('{nomer}', '{tip}', '{god}', '{mesto}')")
            self.connect.con.commit()
            QMessageBox.information(self, 'Сообщение', 'Запись добавлена')
            self.insert()

    def savemest(self):
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            return
        if self.ui.tableWidget.item(row, 0) is None:
            return
        id_mesta = self.ui.tableWidget.item(row, 0).text()
        id_cabineta = self.ui.tableWidget.item(row, 1).text()
        id_sotrudnika = self.ui.tableWidget.item(row, 2).text()
        self.connect.cur.execute(f"SELECT * from rabochie_mesta where id_mesta='{id_mesta}'")
        if not self.connect.cur.fetchone():
            self.connect.cur.execute(f"INSERT INTO rabochie_mesta (id_mesta, id_cabineta, id_sotrudnika) VALUES ('{id_mesta}', '{id_cabineta}', '{id_sotrudnika}')")
            self.connect.con.commit()
            QMessageBox.information(self, 'Сообщение', 'Запись добавлена')
            self.tabmesta()

    def spisat(self):
        row = self.ui.tableWidget.currentRow()
        nomer = self.ui.tableWidget.item(row, 0).text()
        prichina, ok = QInputDialog.getText(self, 'Списания', 'Причина списания:')
        if not ok or not prichina:
            return
        self.connect.cur.execute(f"CALL spisanie_oborudovaniya('{nomer}', '{prichina}')")
        self.connect.con.commit()
        QMessageBox.information(self, 'Сообщение', 'Оборудование списано')
        self.insert()

    def sortirovka(self, index):
        if self.table=='oborudovanie':
            if index == 2:
                self.ui.tableWidget.sortItems(2, self.sort)
                if self.sort == Qt.AscendingOrder:
                    self.sort = Qt.DescendingOrder
                else:
                    self.sort = Qt.AscendingOrder
        elif self.table == 'spisannoe':
            if index == 3:
                self.ui.tableWidget.sortItems(3, self.sort_spis)

                if self.sort_spis == Qt.AscendingOrder:
                    self.sort_spis = Qt.DescendingOrder
                else:
                    self.sort_spis = Qt.AscendingOrder

    def users(self):
        self.table='users'
        self.connect.cur.execute('SELECT login, rol, id_terrotorii, id_sotrudnika FROM users')
        headers=['Логин', 'Роль', 'ID территории', 'ID сотрудника']
        self.data6=self.connect.cur.fetchall()
        self.ui.tableWidget.setRowCount(len(self.data6))
        self.ui.tableWidget.setColumnCount(len(headers))
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        for row, row_data in enumerate(self.data6):
            for col, col_data in enumerate(row_data):
                item=QTableWidgetItem('' if col_data is None else str(col_data))
                if col == 0:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.ui.tableWidget.setItem(row, col, item)
                self.ui.spisat.setEnabled(False)
                self.ui.add.setEnabled(False)
                self.ui.izm.setEnabled(True)


    def vihod(self):
        QApplication.quit()
