from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(625, 565)
        Form.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        Form.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.widget = QtWidgets.QWidget(Form)
        self.widget.setGeometry(QtCore.QRect(30, 30, 550, 500))
        self.widget.setObjectName("widget")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setGeometry(QtCore.QRect(20, 30, 280, 430))
        self.label.setStyleSheet("border-image:url(images/fuente.jpg);\n"
"border-top-left-radius: 50px;")
        self.label.setText("")
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setGeometry(QtCore.QRect(270, 30, 240, 430))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("background-color:rgba(255,255,255,255);\n"
"border-bottom-right-radius: 50px;")
        self.label_2.setText("")
        self.label_2.setOpenExternalLinks(False)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(self.widget)
        self.label_3.setGeometry(QtCore.QRect(340, 80, 100, 40))
        font = QtGui.QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setWeight(75)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.usuario = QtWidgets.QLineEdit(self.widget)
        self.usuario.setGeometry(QtCore.QRect(295, 150, 190, 40))
        self.usuario.setStyleSheet("background-color:rgba(0,0,0,0);\n"
"border:none;\n"
"border-bottom:2px solid rgba(46,82,101,200);\n"
"color:rgba(0,0,0,240);\n"
"padding-bottom:7px;\n"
"\n"
"")
        self.usuario.setObjectName("usuario")
        self.contrasena = QtWidgets.QLineEdit(self.widget)
        self.contrasena.setGeometry(QtCore.QRect(295, 215, 190, 40))
        self.contrasena.setStyleSheet("background-color:rgba(0,0,0,0);\n"
"border:none;\n"
"border-bottom:2px solid rgba(46,82,101,200);\n"
"color:rgba(0,0,0,240);\n"
"padding-bottom:7px;\n"
"\n"
"")
        self.contrasena.setEchoMode(QtWidgets.QLineEdit.Password)
        self.contrasena.setObjectName("contrasena")
        self.ingresar = QtWidgets.QPushButton(self.widget)
        self.ingresar.setGeometry(QtCore.QRect(295, 295, 190, 40))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.ingresar.setFont(font)
        self.ingresar.setStyleSheet("QPushButton#pushButton{\n"
"    background-color: qlineargradient(spread:pad,x1:0,y1:0.505682, x2:1, y2:0.477,stop:0 rgba(11,131,120,219), stop:1 rgba(85,98,112,226));\n"
"    color:rgba(255,255,255,210);\n"
"    border-radius:5px;\n"
"}\n"
"QPushButton#pushButton:hover{\n"
"    background-color: qlineargradient(spread:pad,x1:0,y1:0.505682, x2:1, y2:0.477,stop:0 rgba(150,123,111,219), stop:1 rgba(85,81,84,226));\n"
"}\n"
"\n"
"QPushButton#pushButton:pressed{\n"
"    padding-left:5px;\n"
"    padding-top:5px;\n"
"    background-color:rgba(150,123,111,255);\n"
"}\n"
"")
        self.ingresar.setObjectName("ingresar")
        self.universidad = QtWidgets.QPushButton(self.widget)
        self.universidad.setGeometry(QtCore.QRect(310, 350, 161, 71))
        self.universidad.setStyleSheet("border-image: url(images/universidad.jpg);\n"
"")
        self.universidad.setText("")
        self.universidad.setObjectName("universidad")
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setGeometry(QtCore.QRect(20, 80, 250, 45))
        self.label_4.setStyleSheet("background-color:rgba(255,255,255,255);")
        self.label_4.setText("")
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.widget)
        self.label_5.setGeometry(QtCore.QRect(35, 80, 221, 41))
        font = QtGui.QFont()
        font.setFamily("MS Shell Dlg 2")
        font.setPointSize(20)
        font.setBold(True)
        font.setWeight(75)
        self.label_5.setFont(font)
        self.label_5.setObjectName("label_5")
        self.bot_cerrar = QtWidgets.QPushButton(self.widget)
        self.bot_cerrar.setGeometry(QtCore.QRect(480, 40, 25, 25))
        self.bot_cerrar.setStyleSheet("\n"
"QPushButton{\n"
"border:0px;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"border:3px solid #ffffff;\n"
"background-color:red;\n"
"\n"
"}")
        self.bot_cerrar.setText("")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("images/cerrar.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.bot_cerrar.setIcon(icon)
        self.bot_cerrar.setIconSize(QtCore.QSize(25, 25))
        self.bot_cerrar.setObjectName("bot_cerrar")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label_3.setText(_translate("Form", "LOG IN"))
        self.usuario.setPlaceholderText(_translate("Form", "User Name"))
        self.contrasena.setPlaceholderText(_translate("Form", "Password"))
        self.ingresar.setText(_translate("Form", "Log In "))
        self.label_5.setText(_translate("Form", "MediTech UDEA"))
