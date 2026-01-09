# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'keuangan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDoubleSpinBox,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(613, 511)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(240, 50, 131, 16))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(120, 90, 101, 16))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(120, 180, 71, 16))
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(120, 130, 49, 16))
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(130, 220, 49, 16))
        self.editTanggal = QDateEdit(self.centralwidget)
        self.editTanggal.setObjectName(u"editTanggal")
        self.editTanggal.setGeometry(QRect(230, 90, 110, 25))
        self.comboJenis = QComboBox(self.centralwidget)
        self.comboJenis.addItem("")
        self.comboJenis.addItem("")
        self.comboJenis.setObjectName(u"comboJenis")
        self.comboJenis.setGeometry(QRect(230, 130, 171, 24))
        self.editKeterangan = QLineEdit(self.centralwidget)
        self.editKeterangan.setObjectName(u"editKeterangan")
        self.editKeterangan.setGeometry(QRect(230, 180, 171, 24))
        self.editJumlah = QDoubleSpinBox(self.centralwidget)
        self.editJumlah.setObjectName(u"editJumlah")
        self.editJumlah.setGeometry(QRect(230, 220, 151, 25))
        self.editJumlah.setMaximum(100000000000.000000000000000)
        self.editJumlah.setSingleStep(100000.000000000000000)
        self.btnSimpan = QPushButton(self.centralwidget)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(110, 270, 80, 24))
        self.btnEdit = QPushButton(self.centralwidget)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(210, 270, 80, 24))
        self.btnHapus = QPushButton(self.centralwidget)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(310, 270, 80, 24))
        self.btnReset = QPushButton(self.centralwidget)
        self.btnReset.setObjectName(u"btnReset")
        self.btnReset.setGeometry(QRect(410, 270, 80, 24))
        self.tableKeuangan = QTableWidget(self.centralwidget)
        if (self.tableKeuangan.columnCount() < 5):
            self.tableKeuangan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableKeuangan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableKeuangan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableKeuangan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableKeuangan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableKeuangan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableKeuangan.setObjectName(u"tableKeuangan")
        self.tableKeuangan.setGeometry(QRect(50, 320, 491, 91))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 613, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Data Keuangan", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Tanggal Transaksi", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Keterangan", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Jenis", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Jumlah", None))
        self.comboJenis.setItemText(0, QCoreApplication.translate("MainWindow", u"Pemasukkan", None))
        self.comboJenis.setItemText(1, QCoreApplication.translate("MainWindow", u"Pengeluaran", None))

        self.editJumlah.setPrefix(QCoreApplication.translate("MainWindow", u"Rp", None))
        self.btnSimpan.setText(QCoreApplication.translate("MainWindow", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("MainWindow", u"Hapus", None))
        self.btnReset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        ___qtablewidgetitem = self.tableKeuangan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableKeuangan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Tanggal", None));
        ___qtablewidgetitem2 = self.tableKeuangan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Jenis", None));
        ___qtablewidgetitem3 = self.tableKeuangan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Keterangan", None));
        ___qtablewidgetitem4 = self.tableKeuangan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Jumlah", None));
    # retranslateUi

