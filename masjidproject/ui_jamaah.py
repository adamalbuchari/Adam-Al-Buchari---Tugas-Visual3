# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jamaah.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QTableWidget, QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(542, 557)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.labelJudul = QLabel(self.centralwidget)
        self.labelJudul.setObjectName(u"labelJudul")
        self.labelJudul.setGeometry(QRect(210, 20, 71, 16))
        self.labelNama = QLabel(self.centralwidget)
        self.labelNama.setObjectName(u"labelNama")
        self.labelNama.setGeometry(QRect(80, 60, 71, 16))
        self.labelAlamat = QLabel(self.centralwidget)
        self.labelAlamat.setObjectName(u"labelAlamat")
        self.labelAlamat.setGeometry(QRect(80, 110, 71, 16))
        self.labelNoHP = QLabel(self.centralwidget)
        self.labelNoHP.setObjectName(u"labelNoHP")
        self.labelNoHP.setGeometry(QRect(80, 160, 71, 16))
        self.editNama = QLineEdit(self.centralwidget)
        self.editNama.setObjectName(u"editNama")
        self.editNama.setGeometry(QRect(170, 60, 231, 24))
        self.editAlamat = QLineEdit(self.centralwidget)
        self.editAlamat.setObjectName(u"editAlamat")
        self.editAlamat.setGeometry(QRect(170, 110, 231, 24))
        self.editNoHP = QLineEdit(self.centralwidget)
        self.editNoHP.setObjectName(u"editNoHP")
        self.editNoHP.setGeometry(QRect(170, 160, 231, 24))
        self.labelPekerjaan = QLabel(self.centralwidget)
        self.labelPekerjaan.setObjectName(u"labelPekerjaan")
        self.labelPekerjaan.setGeometry(QRect(80, 210, 71, 16))
        self.editPekerjaan = QLineEdit(self.centralwidget)
        self.editPekerjaan.setObjectName(u"editPekerjaan")
        self.editPekerjaan.setGeometry(QRect(170, 210, 231, 24))
        self.btnSimpan = QPushButton(self.centralwidget)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(90, 270, 80, 24))
        self.btnEdit = QPushButton(self.centralwidget)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(190, 270, 80, 24))
        self.btnHapus = QPushButton(self.centralwidget)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(290, 270, 80, 24))
        self.btnBersih = QPushButton(self.centralwidget)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 270, 80, 24))
        self.tableJamaah = QTableWidget(self.centralwidget)
        if (self.tableJamaah.columnCount() < 5):
            self.tableJamaah.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableJamaah.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableJamaah.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableJamaah.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableJamaah.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableJamaah.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableJamaah.setObjectName(u"tableJamaah")
        self.tableJamaah.setGeometry(QRect(20, 320, 501, 151))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 542, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.labelJudul.setText(QCoreApplication.translate("MainWindow", u"Data Jamaah", None))
        self.labelNama.setText(QCoreApplication.translate("MainWindow", u"Nama", None))
        self.labelAlamat.setText(QCoreApplication.translate("MainWindow", u"Alamat", None))
        self.labelNoHP.setText(QCoreApplication.translate("MainWindow", u"No HP", None))
        self.labelPekerjaan.setText(QCoreApplication.translate("MainWindow", u"Pekerjaan", None))
        self.btnSimpan.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("MainWindow", u"Hapus", None))
        self.btnBersih.setText(QCoreApplication.translate("MainWindow", u"Bersih", None))
        ___qtablewidgetitem = self.tableJamaah.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableJamaah.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Nama", None));
        ___qtablewidgetitem2 = self.tableJamaah.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Alamat", None));
        ___qtablewidgetitem3 = self.tableJamaah.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"No HP", None));
        ___qtablewidgetitem4 = self.tableJamaah.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Pekerjaan", None));
    # retranslateUi

