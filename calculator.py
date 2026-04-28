from PyQt5.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout, QApplication, QWidget, QLineEdit, QPushButton

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")

        self.v_main_lay = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("0")


        self.v_main_lay.addWidget(self.input)

        self.h_lay1 = QHBoxLayout()
        self.btn7 = QPushButton("7")
        self.btn7.clicked.connect(lambda: self.add_text("7"))
        self.btn8 = QPushButton("8")
        self.btn8.clicked.connect(lambda: self.add_text("8"))
        self.btn9 = QPushButton("9")
        self.btn9.clicked.connect(lambda: self.add_text("9"))
        self.btn_d = QPushButton("/")
        self.btn_d.clicked.connect(lambda: self.add_text("/"))

        self.h_lay1.addWidget(self.btn7)
        self.h_lay1.addWidget(self.btn8)
        self.h_lay1.addWidget(self.btn9)
        self.h_lay1.addWidget(self.btn_d)

        self.v_main_lay.addLayout(self.h_lay1)


        self.h_lay2 = QHBoxLayout()
        self.btn4 = QPushButton("4")
        self.btn4.clicked.connect(lambda: self.add_text("7"))
        self.btn5 = QPushButton("5")
        self.btn5.clicked.connect(lambda: self.add_text("8"))
        self.btn6 = QPushButton("6")
        self.btn6.clicked.connect(lambda: self.add_text("9"))
        self.btn_m = QPushButton("*")
        self.btn_m.clicked.connect(lambda: self.add_text("*"))

        self.h_lay2.addWidget(self.btn4)
        self.h_lay2.addWidget(self.btn5)
        self.h_lay2.addWidget(self.btn6)
        self.h_lay2.addWidget(self.btn_m)

        self.v_main_lay.addLayout(self.h_lay2)


        self.h_lay3 = QHBoxLayout()
        self.btn1 = QPushButton("1")
        self.btn1.clicked.connect(lambda: self.add_text("1"))
        self.btn2 = QPushButton("2")
        self.btn2.clicked.connect(lambda: self.add_text("2"))
        self.btn3 = QPushButton("3")
        self.btn3.clicked.connect(lambda: self.add_text("3"))
        self.btn_minus = QPushButton("-")
        self.btn_minus.clicked.connect(lambda: self.add_text("-"))

        self.h_lay3.addWidget(self.btn1)
        self.h_lay3.addWidget(self.btn2)
        self.h_lay3.addWidget(self.btn3)
        self.h_lay3.addWidget(self.btn_minus)

        self.v_main_lay.addLayout(self.h_lay3)


        self.h_lay4 = QHBoxLayout()

        self.btn0 = QPushButton("0")
        self.btn0.clicked.connect(lambda: self.add_text("0"))

        self.btn_clear = QPushButton("Clear")
        self.btn_clear.clicked.connect(self.clear_text)

        self.btn_equal = QPushButton("=")
        self.btn_equal.clicked.connect(self.calculate)

        self.btn_plus = QPushButton("+")
        self.btn_plus.clicked.connect(lambda: self.add_text("+"))

        self.h_lay4.addWidget(self.btn0)
        self.h_lay4.addWidget(self.btn_clear)
        self.h_lay4.addWidget(self.btn_equal)
        self.h_lay4.addWidget(self.btn_plus)

        self.v_main_lay.addLayout(self.h_lay4)

        self.setLayout(self.v_main_lay)

    def add_text(self, text):
        old_t = self.input.text()
        self.input.setText(old_t + text)

    def clear_text(self):
        self.input.clear()

    def calculate(self):
        try:
            result = eval(self.input.text())
            self.input.setText(str(result))
        except:
            self.input.setText("Error")


app = QApplication([])
win = MyWindow()
win.show()
app.exec_()