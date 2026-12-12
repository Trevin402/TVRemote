# Final Project 1 - TV Remote Simulator
# Author: Trevin Sabin
# Based on the Television class from Lab 12.
# ChatGPT provided starting code for the GUI, project idea

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QProgressBar
from television import Television
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

def main():
    app = QApplication(sys.argv)
    tv = Television()
    window = QWidget()
    window.setWindowTitle("Tv Remote")
    window.resize(600, 500)

    screen = QLabel(window)
    screen. setGeometry(25, 20, 550, 250)
    screen.setStyleSheet("background-color: black;")
    power_button = QPushButton("Power" , window)
    power_button.setGeometry(25, 290, 100, 40)
    mute_button = QPushButton("Mute", window)
    mute_button.setGeometry(135, 290, 100, 40)

    channel_up_button = QPushButton("CH +", window)
    channel_up_button.setGeometry(25, 340, 100, 40)

    channel_down_button = QPushButton("CH -", window)
    channel_down_button.setGeometry(135, 340, 100, 40)

    volume_up_button = QPushButton("VOL +", window)
    volume_up_button.setGeometry(25, 390, 100, 40)

    volume_down_button = QPushButton("VOL -", window)
    volume_down_button.setGeometry(135, 390, 100, 40)
    def turn_power():
        tv.power()

    status_label = QLabel(str(tv), window)
    status_label.setGeometry(25, 440, 550, 30)
    volume_bar = QProgressBar(window)
    volume_bar.setGeometry(270, 290, 300, 30)

    button_1 = QPushButton("1", window)
    button_1.setGeometry(300, 320, 60, 30)

    button_2 = QPushButton("2", window)
    button_2.setGeometry(370, 320, 60, 30)

    button_3 = QPushButton("3", window)
    button_3.setGeometry(440, 320, 60, 30)

    button_4 = QPushButton("4", window)
    button_4.setGeometry(300, 350, 60, 30)

    button_5 = QPushButton("5", window)
    button_5.setGeometry(370, 350, 60, 30)

    button_6 = QPushButton("6", window)
    button_6.setGeometry(440, 350, 60, 30)

    button_7 = QPushButton("7", window)
    button_7.setGeometry(300, 380, 60, 30)

    button_8 = QPushButton("8", window)
    button_8.setGeometry(370, 380, 60, 30)

    button_9 = QPushButton("9", window)
    button_9.setGeometry(440, 380, 60, 30)
    volume_bar.setRange(0, 100)
    volume_bar.setValue(0)

    def update_status():
        status_label.setText(str(tv))
        volume_bar.setValue(tv.get_volume())

        # Channel images were obtained through Google Images.
        # Images are used for educational demonstration purposes.
        # Original images are not my own work.

        images = [
            "Football.jpeg",
            "Basketball.jpeg",
            "Entertainment.jpg",
            "pbs.jpg",
            "Movie.jpg",
            "Cartoon.jpg",
            "weather.jpeg",
            "Golf.jpeg",
            "Music.jpeg"
        ]

        if tv.get_status() == True:
            channel = tv.get_channel()
            picture = QPixmap("images/" + images[channel - 1])
            screen.setPixmap(picture.scaled(
                550, 250, Qt.AspectRatioMode.KeepAspectRatio))
            screen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        else:
            screen.clear()
            screen.setStyleSheet("background-color: black;")

    power_button.clicked.connect(turn_power)
    power_button.clicked.connect(update_status)

    channel_up_button.clicked.connect(tv.channel_up)
    channel_up_button.clicked.connect(update_status)

    channel_down_button.clicked.connect(tv.channel_down)
    channel_down_button.clicked.connect(update_status)

    volume_up_button.clicked.connect(tv.volume_up)
    volume_up_button.clicked.connect(update_status)

    volume_down_button.clicked.connect(tv.volume_down)
    volume_down_button.clicked.connect(update_status)

    mute_button.clicked.connect(tv.mute)
    mute_button.clicked.connect(update_status)

    button_1.clicked.connect(lambda: tv.set_channel(1))
    button_2.clicked.connect(lambda: tv.set_channel(2))
    button_3.clicked.connect(lambda: tv.set_channel(3))
    button_4.clicked.connect(lambda: tv.set_channel(4))
    button_5.clicked.connect(lambda: tv.set_channel(5))
    button_6.clicked.connect(lambda: tv.set_channel(6))
    button_7.clicked.connect(lambda: tv.set_channel(7))
    button_8.clicked.connect(lambda: tv.set_channel(8))
    button_9.clicked.connect(lambda: tv.set_channel(9))

    button_1.clicked.connect(update_status)
    button_2.clicked.connect(update_status)
    button_3.clicked.connect(update_status)
    button_4.clicked.connect(update_status)
    button_5.clicked.connect(update_status)
    button_6.clicked.connect(update_status)
    button_7.clicked.connect(update_status)
    button_8.clicked.connect(update_status)
    button_9.clicked.connect(update_status)

    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
