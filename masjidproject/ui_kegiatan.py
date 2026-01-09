# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kegiatan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(588, 497)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(250, 20, 81, 16))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(80, 80, 81, 16))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(80, 140, 91, 16))
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(80, 190, 91, 16))
        self.comboMubaligh = QComboBox(self.centralwidget)
        self.comboMubaligh.setObjectName(u"comboMubaligh")
        self.comboMubaligh.setGeometry(QRect(200, 240, 131, 24))
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(80, 240, 81, 16))
        self.editNamaKegiatan = QLineEdit(self.centralwidget)
        self.editNamaKegiatan.setObjectName(u"editNamaKegiatan")
        self.editNamaKegiatan.setGeometry(QRect(200, 80, 211, 24))
        self.editLokasi = QLineEdit(self.centralwidget)
        self.editLokasi.setObjectName(u"editLokasi")
        self.editLokasi.setGeometry(QRect(200, 190, 211, 24))
        self.tableKegiatan = QTableWidget(self.centralwidget)
        if (self.tableKegiatan.columnCount() < 5):
            self.tableKegiatan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableKegiatan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableKegiatan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableKegiatan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableKegiatan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableKegiatan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableKegiatan.setObjectName(u"tableKegiatan")
        self.tableKegiatan.setGeometry(QRect(50, 330, 501, 121))
        self.btnSimpan = QPushButton(self.centralwidget)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(90, 290, 80, 24))
        self.btnEdit = QPushButton(self.centralwidget)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(190, 290, 80, 24))
        self.btnHapus = QPushButton(self.centralwidget)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(280, 290, 80, 24))
        self.btnReset = QPushButton(self.centralwidget)
        self.btnReset.setObjectName(u"btnReset")
        self.btnReset.setGeometry(QRect(380, 290, 80, 24))
        self.editTanggal = QDateEdit(self.centralwidget)
        self.editTanggal.setObjectName(u"editTanggal")
        self.editTanggal.setGeometry(QRect(200, 140, 171, 25))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 588, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Data Kegiatan", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Nama Kegiatan", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Tanggal Kegiatan", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Lokasi Kegiatan", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Pilih Mubaligh", None))
        ___qtablewidgetitem = self.tableKegiatan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableKegiatan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Nama Kegiatan", None));
        ___qtablewidgetitem2 = self.tableKegiatan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Tanggal", None));
        ___qtablewidgetitem3 = self.tableKegiatan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Lokasi", None));
        ___qtablewidgetitem4 = self.tableKegiatan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Mubaligh", None));
        self.btnSimpan.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("MainWindow", u"Hapus", None))
        self.btnReset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
    # retranslateUi

