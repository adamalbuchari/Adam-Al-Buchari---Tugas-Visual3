import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMenuBar, QWidget
from PySide6.QtGui import QAction

# Import semua form
from jamaah import Jamaah
from mubaligh import Mubaligh
from kegiatan import Kegiatan
from keuangan import Keuangan

class Main(QMainWindow):
    def __init__(self):
        super().__init__()

        # Set properti window
        self.setWindowTitle("Sistem Informasi Masjid")
        self.resize(800, 600)

        # Buat central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Buat MenuBar
        self.buat_menu()

    def buat_menu(self):
        # Buat menu bar
        menubar = self.menuBar()

        # Buat menu Data
        menu_data = menubar.addMenu("Data")

        # Tambahkan action Jamaah
        action_jamaah = QAction("Jamaah", self)
        action_jamaah.triggered.connect(self.buka_jamaah)
        menu_data.addAction(action_jamaah)

        # Tambahkan action Mubaligh
        action_mubaligh = QAction("Mubaligh", self)
        action_mubaligh.triggered.connect(self.buka_mubaligh)
        menu_data.addAction(action_mubaligh)

        # Tambahkan action Kegiatan
        action_kegiatan = QAction("Kegiatan", self)
        action_kegiatan.triggered.connect(self.buka_kegiatan)
        menu_data.addAction(action_kegiatan)

        # Tambahkan action Keuangan
        action_keuangan = QAction("Keuangan", self)
        action_keuangan.triggered.connect(self.buka_keuangan)
        menu_data.addAction(action_keuangan)

    def buka_jamaah(self):
        self.form_jamaah = Jamaah()
        self.form_jamaah.show()

    def buka_mubaligh(self):
        self.form_mubaligh = Mubaligh()
        self.form_mubaligh.show()

    def buka_kegiatan(self):
        self.form_kegiatan = Kegiatan()
        self.form_kegiatan.show()

    def buka_keuangan(self):
        self.form_keuangan = Keuangan()
        self.form_keuangan.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())
