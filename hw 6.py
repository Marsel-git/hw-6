import sys
import sqlite3
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                              QLineEdit, QPushButton, QListWidget)

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Люди")
        self.resize(400, 400)

        self.conn = sqlite3.connect("people.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS people (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)")
        self.conn.commit()

        self.layout = QVBoxLayout()

        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("ID")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Имя")

        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Возраст")

        self.add_btn = QPushButton("Добавить человека")
        self.show_btn = QPushButton("Показать всех")
        self.delete_btn = QPushButton("Удалить человека")
        self.edit_btn = QPushButton("Редактировать человека")

        self.list_widget = QListWidget()

        self.layout.addWidget(self.id_input)
        self.layout.addWidget(self.name_input)
        self.layout.addWidget(self.age_input)
        self.layout.addWidget(self.add_btn)
        self.layout.addWidget(self.show_btn)
        self.layout.addWidget(self.delete_btn)
        self.layout.addWidget(self.edit_btn)
        self.layout.addWidget(self.list_widget)

        self.setLayout(self.layout)

        self.add_btn.clicked.connect(self.add_person)
        self.show_btn.clicked.connect(self.show_people)
        self.delete_btn.clicked.connect(self.delete_person)
        self.edit_btn.clicked.connect(self.edit_person)

    def add_person(self):
        name = self.name_input.text()
        age = self.age_input.text()
        if name and age.isdigit():
            self.cursor.execute("INSERT INTO people (name, age) VALUES (?, ?)", (name, int(age)))
            self.conn.commit()
            self.show_people()

    def show_people(self):
        self.list_widget.clear()
        self.cursor.execute("SELECT * FROM people")
        for person in self.cursor.fetchall():
            self.list_widget.addItem(f"{person[0]}: {person[1]} ({person[2]} лет)")

    def delete_person(self):
        id_ = self.id_input.text()
        if id_.isdigit():
            self.cursor.execute("DELETE FROM people WHERE id=?", (int(id_),))
            self.conn.commit()
            self.show_people()

    def edit_person(self):
        id_ = self.id_input.text()
        name = self.name_input.text()
        age = self.age_input.text()
        if id_.isdigit() and name and age.isdigit():
            self.cursor.execute("UPDATE people SET name=?, age=? WHERE id=?", (name, int(age), int(id_)))
            self.conn.commit()
            self.show_people()

app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec())