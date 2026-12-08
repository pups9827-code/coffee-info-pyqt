import sqlite3
import sys
from pathlib import Path

from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem


class CoffeeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        folder = Path(__file__).resolve().parent
        uic.loadUi(str(folder / 'main.ui'), self)
        self.load_coffee(folder / 'coffee.sqlite')

    def load_coffee(self, database):
        try:
            # Режим read-only не создаст пустую базу, если файл потерян.
            with sqlite3.connect(database.as_uri() + '?mode=ro', uri=True) as connection:
                rows = connection.execute(
                    'SELECT id, name, roast, form, taste, price, package FROM coffee ORDER BY id'
                ).fetchall()
        except sqlite3.Error as error:
            QMessageBox.critical(self, 'Ошибка базы данных', str(error))
            return

        self.tableWidget.setRowCount(len(rows))
        for row_number, row in enumerate(rows):
            for column, value in enumerate(row):
                self.tableWidget.setItem(row_number, column, QTableWidgetItem(str(value)))
        self.tableWidget.resizeColumnsToContents()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CoffeeWindow()
    window.show()
    sys.exit(app.exec_())
