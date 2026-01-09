# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(456, 283)
        self.actionMubaligh = QAction(Main)
        self.actionMubaligh.setObjectName(u"actionMubaligh")
        self.actionJamaah = QAction(Main)
        self.actionJamaah.setObjectName(u"actionJamaah")
        self.actionKegiatan = QAction(Main)
        self.actionKegiatan.setObjectName(u"actionKegiatan")
        self.actionKeuangan = QAction(Main)
        self.actionKeuangan.setObjectName(u"actionKeuangan")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 456, 21))
        self.menuPilih_Fitur = QMenu(self.menubar)
        self.menuPilih_Fitur.setObjectName(u"menuPilih_Fitur")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuPilih_Fitur.menuAction())
        self.menuPilih_Fitur.addSeparator()
        self.menuPilih_Fitur.addAction(self.actionJamaah)
        self.menuPilih_Fitur.addAction(self.actionKegiatan)
        self.menuPilih_Fitur.addAction(self.actionKeuangan)
        self.menuPilih_Fitur.addAction(self.actionMubaligh)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionMubaligh.setText(QCoreApplication.translate("Main", u"Mubaligh", None))
        self.actionJamaah.setText(QCoreApplication.translate("Main", u"Jamaah", None))
        self.actionKegiatan.setText(QCoreApplication.translate("Main", u"Kegiatan", None))
        self.actionKeuangan.setText(QCoreApplication.translate("Main", u"Keuangan", None))
        self.menuPilih_Fitur.setTitle(QCoreApplication.translate("Main", u"Pilih Fitur", None))
    # retranslateUi

