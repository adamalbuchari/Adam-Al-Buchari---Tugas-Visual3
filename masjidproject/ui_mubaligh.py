# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mubaligh.ui'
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
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(280, 50, 91, 16))
        self.labelNama = QLabel(self.centralwidget)
        self.labelNama.setObjectName(u"labelNama")
        self.labelNama.setGeometry(QRect(140, 110, 49, 16))
        self.labelAlamat = QLabel(self.centralwidget)
        self.labelAlamat.setObjectName(u"labelAlamat")
        self.labelAlamat.setGeometry(QRect(140, 160, 49, 16))
        self.labelNoHP = QLabel(self.centralwidget)
        self.labelNoHP.setObjectName(u"labelNoHP")
        self.labelNoHP.setGeometry(QRect(140, 210, 49, 16))
        self.labelKeahlian = QLabel(self.centralwidget)
        self.labelKeahlian.setObjectName(u"labelKeahlian")
        self.labelKeahlian.setGeometry(QRect(140, 260, 49, 16))
        self.editNama = QLineEdit(self.centralwidget)
        self.editNama.setObjectName(u"editNama")
        self.editNama.setGeometry(QRect(260, 110, 241, 24))
        self.editAlamat = QLineEdit(self.centralwidget)
        self.editAlamat.setObjectName(u"editAlamat")
        self.editAlamat.setGeometry(QRect(260, 160, 241, 24))
        self.editNoHP = QLineEdit(self.centralwidget)
        self.editNoHP.setObjectName(u"editNoHP")
        self.editNoHP.setGeometry(QRect(260, 210, 241, 24))
        self.editKeahlian = QLineEdit(self.centralwidget)
        self.editKeahlian.setObjectName(u"editKeahlian")
        self.editKeahlian.setGeometry(QRect(260, 260, 241, 24))
        self.btnSimpan = QPushButton(self.centralwidget)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(120, 340, 80, 24))
        self.btnEdit = QPushButton(self.centralwidget)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(230, 340, 80, 24))
        self.btnHapus = QPushButton(self.centralwidget)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(340, 340, 80, 24))
        self.btnReset = QPushButton(self.centralwidget)
        self.btnReset.setObjectName(u"btnReset")
        self.btnReset.setGeometry(QRect(450, 340, 80, 24))
        self.tableMubaligh = QTableWidget(self.centralwidget)
        if (self.tableMubaligh.columnCount() < 5):
            self.tableMubaligh.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableMubaligh.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableMubaligh.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableMubaligh.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableMubaligh.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableMubaligh.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableMubaligh.setObjectName(u"tableMubaligh")
        self.tableMubaligh.setGeometry(QRect(130, 410, 501, 111))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Data Mubaligh", None))
        self.labelNama.setText(QCoreApplication.translate("MainWindow", u"Nama", None))
        self.labelAlamat.setText(QCoreApplication.translate("MainWindow", u"Alamat", None))
        self.labelNoHP.setText(QCoreApplication.translate("MainWindow", u"No HP", None))
        self.labelKeahlian.setText(QCoreApplication.translate("MainWindow", u"Keahlian", None))
        self.btnSimpan.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("MainWindow", u"Hapus", None))
        self.btnReset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        ___qtablewidgetitem = self.tableMubaligh.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableMubaligh.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Nama", None));
        ___qtablewidgetitem2 = self.tableMubaligh.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Alamat", None));
        ___qtablewidgetitem3 = self.tableMubaligh.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"No HP", None));
        ___qtablewidgetitem4 = self.tableMubaligh.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Keahlian", None));
    # retranslateUi

