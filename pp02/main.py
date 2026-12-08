import sys
import hashlib
from PyQt5.QtWidgets import QApplication, QWidget, QMessageBox
from PyQt5 import uic
from podcl import Connect
from table import Widget2
from ruc import Widget3
from sot import Widget4
from sk import Widget5
from form1 import Ui_Widget1

class Widget1(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_Widget1()
        self.ui.setupUi(self)
        self.connect=Connect()
        self.okno = None
        self.login = 0
        self.parol = 0
        self.ui.vhod.clicked.connect(self.auth)
        self.ui.reg.clicked.connect(self.reg)

    def auth(self):
        self.login = self.ui.login.text()
        self.parol = self.ui.parol.text()
        hash_parol = hashlib.sha256(self.parol.encode()).hexdigest()
        cursor = self.connect.cur
        cursor.execute("SELECT rol, id_terrotorii, id_sotrudnika FROM users WHERE login = %s AND parol = %s", (self.login, hash_parol))
        outpu = cursor.fetchone()
        if outpu is None:
            QMessageBox.information(self, "Сообщение", "Пользователь не зарегестрирован")
            return

        rol, id_terrotorii, id_sotrudnika = outpu
        if rol == 'Администратор':
            self.okno = Widget2()
        elif rol == 'Руководитель территории':
            self.okno = Widget3(id_terrotorii)
        elif rol == 'Сотрудник':
            self.okno=Widget4(id_sotrudnika)
        elif rol == 'Администратор склада':
            self.okno=Widget5()
        else:
            QMessageBox.warning(self, "Предупреждение", f"Для роли {rol} пока нет окна")
            return
        QMessageBox.information(self, "Сообщение", "Вход совершен")
        self.okno.show()
        self.close()

    def reg(self):
        self.login = self.ui.login.text()
        self.parol = self.ui.parol.text()
        if not self.login or not self.parol:
            QMessageBox.warning(self,"Предупреждение", "Поля логин и пароль не должны быть пустыми")
            return
        else:
            self.connect.cur.execute(f"SELECT * from users where login='{self.login}'")
            outpu=self.connect.cur.fetchone()
        if outpu:
            QMessageBox.warning(self, 'Предупреждение', 'Такой пользователь уже зарегистрирован')
            return
        else:
            hash_parol = hashlib.sha256(self.parol.encode()).hexdigest()
            self.connect.cur.execute(f"INSERT INTO users (login, parol) VALUES ('{self.login}', '{hash_parol}')")
            self.connect.con.commit()
            QMessageBox.information(self,'Сообщение', 'пользователь зарегистрирован')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = Widget1()
    widget.show()
    app.exec()

