from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(723, 414)
        MainWindow.setMinimumSize(QtCore.QSize(400, 0))
        MainWindow.setStyleSheet("")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.frame_superior = QtWidgets.QFrame(self.centralwidget)
        self.frame_superior.setMinimumSize(QtCore.QSize(0, 35))
        self.frame_superior.setMaximumSize(QtCore.QSize(16777215, 50))
        self.frame_superior.setStyleSheet("\n"
"QFrame{\n"
"border-top-left-radius: 20px;\n"
"border-bottom-left-radius: 20px;\n"
"\n"
"background-color: qlineargradient(spread:pad,x1:0,y1:0.505682, x2:1, y2:0.477,stop:0 rgba(11,131,120,219), stop:1 rgba(85,98,112,226));\n"
"\n"
"}\n"
"")
        self.frame_superior.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_superior.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_superior.setObjectName("frame_superior")
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout(self.frame_superior)
        self.horizontalLayout_8.setContentsMargins(2, 0, 2, 0)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.bt_menu = QtWidgets.QPushButton(self.frame_superior)
        self.bt_menu.setMinimumSize(QtCore.QSize(200, 0))
        self.bt_menu.setMaximumSize(QtCore.QSize(200, 16777215))
        self.bt_menu.setStyleSheet("QPushButton{\n"
"background-color: rgba(11, 131, 120, 0.1);\n"
"font: 87 12pt \"Arial Narrow\";\n"
"border-radius:0px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: white;\n"
"font: 87 12pt \"Arial Narrow\";\n"
"\n"
"}\n"
"")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("images/barra-de-menus.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_menu.setIcon(icon)
        self.bt_menu.setIconSize(QtCore.QSize(24, 24))
        self.bt_menu.setAutoDefault(False)
        self.bt_menu.setDefault(False)
        self.bt_menu.setFlat(False)
        self.bt_menu.setObjectName("bt_menu")
        self.horizontalLayout_8.addWidget(self.bt_menu, 0, QtCore.Qt.AlignLeft)
        spacerItem = QtWidgets.QSpacerItem(265, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_8.addItem(spacerItem)
        self.bt_minimizar = QtWidgets.QPushButton(self.frame_superior)
        self.bt_minimizar.setMinimumSize(QtCore.QSize(35, 35))
        self.bt_minimizar.setStyleSheet("QPushButton{\n"
"border:0px;\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"border:5px solid #ffffff;\n"
"background-color:#ffff00;\n"
"\n"
"}\n"
"")
        self.bt_minimizar.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("images/minimizar.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_minimizar.setIcon(icon1)
        self.bt_minimizar.setIconSize(QtCore.QSize(32, 32))
        self.bt_minimizar.setFlat(False)
        self.bt_minimizar.setObjectName("bt_minimizar")
        self.horizontalLayout_8.addWidget(self.bt_minimizar, 0, QtCore.Qt.AlignRight)
        self.bt_restaurar = QtWidgets.QPushButton(self.frame_superior)
        self.bt_restaurar.setMaximumSize(QtCore.QSize(35, 35))
        self.bt_restaurar.setStyleSheet("QPushButton{\n"
"border:0px;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"border:5px solid #ffffff;\n"
"background-color:#55ff00;\n"
"\n"
"}\n"
"")
        self.bt_restaurar.setText("")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("images/restaurar.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_restaurar.setIcon(icon2)
        self.bt_restaurar.setIconSize(QtCore.QSize(30, 30))
        self.bt_restaurar.setObjectName("bt_restaurar")
        self.horizontalLayout_8.addWidget(self.bt_restaurar, 0, QtCore.Qt.AlignRight)
        self.bt_maximizar = QtWidgets.QPushButton(self.frame_superior)
        self.bt_maximizar.setMaximumSize(QtCore.QSize(35, 35))
        self.bt_maximizar.setStyleSheet("QPushButton{\n"
"border:0px;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"border:5px solid #ffffff;\n"
"background-color:#55ff00;\n"
"\n"
"}\n"
"")
        self.bt_maximizar.setText("")
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap("images/maximizar.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_maximizar.setIcon(icon3)
        self.bt_maximizar.setIconSize(QtCore.QSize(31, 31))
        self.bt_maximizar.setObjectName("bt_maximizar")
        self.horizontalLayout_8.addWidget(self.bt_maximizar, 0, QtCore.Qt.AlignRight)
        self.bt_cerrar = QtWidgets.QPushButton(self.frame_superior)
        self.bt_cerrar.setMaximumSize(QtCore.QSize(35, 16777215))
        self.bt_cerrar.setStyleSheet("QPushButton{\n"
"border:0px;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"border:4px solid #ffffff;\n"
"background-color:red;\n"
"\n"
"}\n"
"")
        self.bt_cerrar.setText("")
        icon4 = QtGui.QIcon()
        icon4.addPixmap(QtGui.QPixmap("images/cerrar.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_cerrar.setIcon(icon4)
        self.bt_cerrar.setIconSize(QtCore.QSize(33, 33))
        self.bt_cerrar.setObjectName("bt_cerrar")
        self.horizontalLayout_8.addWidget(self.bt_cerrar, 0, QtCore.Qt.AlignRight)
        self.verticalLayout.addWidget(self.frame_superior)
        self.frame_inferior = QtWidgets.QFrame(self.centralwidget)
        self.frame_inferior.setStyleSheet("")
        self.frame_inferior.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_inferior.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_inferior.setObjectName("frame_inferior")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.frame_inferior)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.frame_lateral = QtWidgets.QFrame(self.frame_inferior)
        self.frame_lateral.setMinimumSize(QtCore.QSize(200, 0))
        self.frame_lateral.setMaximumSize(QtCore.QSize(0, 16777215))
        self.frame_lateral.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.frame_lateral.setAutoFillBackground(False)
        self.frame_lateral.setStyleSheet("\n"
"QFrame{\n"
"background-color: qlineargradient(spread:pad,x1:0,y1:0.505682, x2:1, y2:0.477,stop:0 rgba(11,131,120,219), stop:1 rgba(85,98,112,226));\n"
"}\n"
"\n"
"\n"
"\n"
"QPushButton{\n"
"background-color: qlineargradient(spread:pad,x1:0,y1:0.505682, x2:1, y2:0.477,stop:0 rgba(9,101,100,240), stop:1 rgba(75,58,102,206));\n"
"border-top-left-radius: 20px;\n"
"border-bottom-left-radius: 20px;\n"
"\n"
"font: 75 12pt \"Arial Narrow\";\n"
"    \n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: white;\n"
"border-top-left-radius: 20px;\n"
"border-bottom-left-radius: 20px;\n"
"\n"
"font: 75 12pt \"Arial Narrow\";\n"
"}")
        self.frame_lateral.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_lateral.setFrameShadow(QtWidgets.QFrame.Plain)
        self.frame_lateral.setObjectName("frame_lateral")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame_lateral)
        self.verticalLayout_2.setContentsMargins(0, 12, 0, 10)
        self.verticalLayout_2.setSpacing(20)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.bt_inicio = QtWidgets.QPushButton(self.frame_lateral)
        self.bt_inicio.setMinimumSize(QtCore.QSize(0, 40))
        self.bt_inicio.setContextMenuPolicy(QtCore.Qt.DefaultContextMenu)
        self.bt_inicio.setLayoutDirection(QtCore.Qt.LeftToRight)
        icon5 = QtGui.QIcon()
        icon5.addPixmap(QtGui.QPixmap("images/iniciologo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_inicio.setIcon(icon5)
        self.bt_inicio.setIconSize(QtCore.QSize(38, 38))
        self.bt_inicio.setObjectName("bt_inicio")
        self.verticalLayout_2.addWidget(self.bt_inicio)
        self.bt_uno = QtWidgets.QPushButton(self.frame_lateral)
        self.bt_uno.setMinimumSize(QtCore.QSize(0, 40))
        font = QtGui.QFont()
        font.setFamily("Arial Narrow")
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.bt_uno.setFont(font)
        self.bt_uno.setToolTipDuration(0)
        self.bt_uno.setStyleSheet("font: 12pt")
        icon6 = QtGui.QIcon()
        icon6.addPixmap(QtGui.QPixmap("images/dicom3.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_uno.setIcon(icon6)
        self.bt_uno.setIconSize(QtCore.QSize(38, 38))
        self.bt_uno.setObjectName("bt_uno")
        self.verticalLayout_2.addWidget(self.bt_uno)
        self.bt_dos = QtWidgets.QPushButton(self.frame_lateral)
        self.bt_dos.setMinimumSize(QtCore.QSize(0, 40))
        self.bt_dos.setStyleSheet("font: 12pt")
        icon7 = QtGui.QIcon()
        icon7.addPixmap(QtGui.QPixmap("images/logopngjpg.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_dos.setIcon(icon7)
        self.bt_dos.setIconSize(QtCore.QSize(38, 38))
        self.bt_dos.setAutoDefault(True)
        self.bt_dos.setObjectName("bt_dos")
        self.verticalLayout_2.addWidget(self.bt_dos)
        self.bt_tres = QtWidgets.QPushButton(self.frame_lateral)
        self.bt_tres.setMinimumSize(QtCore.QSize(0, 40))
        self.bt_tres.setStyleSheet("font: 12pt")
        icon8 = QtGui.QIcon()
        icon8.addPixmap(QtGui.QPixmap("images/logocsv.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_tres.setIcon(icon8)
        self.bt_tres.setIconSize(QtCore.QSize(38, 38))
        self.bt_tres.setObjectName("bt_tres")
        self.verticalLayout_2.addWidget(self.bt_tres)
        self.bt_cuatro = QtWidgets.QPushButton(self.frame_lateral)
        self.bt_cuatro.setMinimumSize(QtCore.QSize(0, 40))
        self.bt_cuatro.setStyleSheet("")
        icon9 = QtGui.QIcon()
        icon9.addPixmap(QtGui.QPixmap("images/logomat.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bt_cuatro.setIcon(icon9)
        self.bt_cuatro.setIconSize(QtCore.QSize(38, 38))
        self.bt_cuatro.setObjectName("bt_cuatro")
        self.verticalLayout_2.addWidget(self.bt_cuatro)
        spacerItem1 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_2.addItem(spacerItem1)
        self.label_2 = QtWidgets.QLabel(self.frame_lateral)
        font = QtGui.QFont()
        font.setFamily("Arial Narrow")
        font.setPointSize(15)
        font.setBold(True)
        font.setItalic(False)
        font.setWeight(75)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("font: bold 15pt \"Arial Narrow\";\n"
"background-color: rgba(11, 131, 120, 0.1)")
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.verticalLayout_2.addWidget(self.label_2)
        self.horizontalLayout.addWidget(self.frame_lateral, 0, QtCore.Qt.AlignLeft)
        self.frame_contenedor = QtWidgets.QFrame(self.frame_inferior)
        self.frame_contenedor.setStyleSheet("")
        self.frame_contenedor.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_contenedor.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_contenedor.setLineWidth(1)
        self.frame_contenedor.setObjectName("frame_contenedor")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frame_contenedor)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.stackedWidget = QtWidgets.QStackedWidget(self.frame_contenedor)
        self.stackedWidget.setMinimumSize(QtCore.QSize(0, 0))
        self.stackedWidget.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.stackedWidget.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.stackedWidget.setFrameShadow(QtWidgets.QFrame.Plain)
        self.stackedWidget.setLineWidth(0)
        self.stackedWidget.setObjectName("stackedWidget")
        self.page = QtWidgets.QWidget()
        self.page.setObjectName("page")
        self.verticalLayout_9 = QtWidgets.QVBoxLayout(self.page)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.label = QtWidgets.QLabel(self.page)
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("images/dicom128.png"))
        self.label.setScaledContents(False)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setIndent(0)
        self.label.setObjectName("label")
        self.verticalLayout_9.addWidget(self.label)
        self.stackedWidget.addWidget(self.page)
        self.page_uno = QtWidgets.QWidget()
        self.page_uno.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.page_uno.setObjectName("page_uno")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.page_uno)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.bot_DICOM = QtWidgets.QPushButton(self.page_uno)
        self.bot_DICOM.setStyleSheet("background-color: rgb(85, 170, 255);\n"
"font: 87 36pt \"Arial Black\";")
        self.bot_DICOM.setObjectName("bot_DICOM")
        self.verticalLayout_4.addWidget(self.bot_DICOM)
        self.stackedWidget.addWidget(self.page_uno)
        self.page_dos = QtWidgets.QWidget()
        self.page_dos.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.page_dos.setObjectName("page_dos")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.page_dos)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.bot_IMG = QtWidgets.QPushButton(self.page_dos)
        self.bot_IMG.setStyleSheet("background-color: rgb(255, 0, 127);\n"
"font: 87 36pt \"Arial Black\";")
        self.bot_IMG.setObjectName("bot_IMG")
        self.verticalLayout_5.addWidget(self.bot_IMG)
        self.stackedWidget.addWidget(self.page_dos)
        self.page_tres = QtWidgets.QWidget()
        self.page_tres.setObjectName("page_tres")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.page_tres)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.bot_CSV = QtWidgets.QPushButton(self.page_tres)
        self.bot_CSV.setStyleSheet("background-color: rgb(255, 255, 0);\n"
"font: 87 36pt \"Arial Black\";")
        self.bot_CSV.setObjectName("bot_CSV")
        self.verticalLayout_6.addWidget(self.bot_CSV)
        self.stackedWidget.addWidget(self.page_tres)
        self.page_cuatro = QtWidgets.QWidget()
        self.page_cuatro.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.page_cuatro.setObjectName("page_cuatro")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.page_cuatro)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.bot_MAT = QtWidgets.QPushButton(self.page_cuatro)
        self.bot_MAT.setStyleSheet("background-color: rgb(85, 255, 0);\n"
"font: 87 36pt \"Arial Black\";")
        self.bot_MAT.setObjectName("bot_MAT")
        self.verticalLayout_7.addWidget(self.bot_MAT)
        self.stackedWidget.addWidget(self.page_cuatro)
        self.page_cinco = QtWidgets.QWidget()
        self.page_cinco.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.page_cinco.setObjectName("page_cinco")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout(self.page_cinco)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.stackedWidget.addWidget(self.page_cinco)
        self.verticalLayout_3.addWidget(self.stackedWidget)
        self.horizontalLayout.addWidget(self.frame_contenedor)
        self.verticalLayout.addWidget(self.frame_inferior)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.stackedWidget.setCurrentIndex(1)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.bt_menu.setText(_translate("MainWindow", "    MENU "))
        self.bt_inicio.setText(_translate("MainWindow", "       INICIO             "))
        self.bt_uno.setText(_translate("MainWindow", "   ARCHIVOS DICOM"))
        self.bt_dos.setText(_translate("MainWindow", " ARCHIVOS JPG/PNG   "))
        self.bt_tres.setText(_translate("MainWindow", "    ARCHIVOS CSV"))
        self.bt_cuatro.setText(_translate("MainWindow", "    ARCHIVOS MAT"))
        self.label_2.setText(_translate("MainWindow", "MediTech UDEA"))
        self.bot_DICOM.setText(_translate("MainWindow", "1"))
        self.bot_IMG.setText(_translate("MainWindow", "2"))
        self.bot_CSV.setText(_translate("MainWindow", "3"))
        self.bot_MAT.setText(_translate("MainWindow", "4"))
