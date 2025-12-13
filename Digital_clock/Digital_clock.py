import sys
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QFontDatabase

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(700, 500, 200, 100)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet("font-size: 100px;"
                                      "color: hsl(111, 100%, 50%)"
                                      )
        self.setStyleSheet("background-color: black")

        font_id = QFontDatabase.addApplicationFont("f:/Intro_to_Python/Digital_clock/DS-DIGII.TTF")
        font_fam = QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font = QFont(font_fam, 100)
        self.time_label.setFont(my_font)

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

    def update_time(self):
        curr_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(curr_time)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())

        