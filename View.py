from views_files.uiMenu import *
from views_files.uiLogin import *
from views_files.uiImageViewer import *
from views_files.uiCSVViewer import *

from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5 import QtWidgets, uic
from PyQt5.QtGui import QIntValidator, QRegExpValidator
from PyQt5.QtCore import Qt,QRegExp
from PyQt5.QtWidgets import QApplication, QMainWindow, QDialog, QMessageBox
from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow, QFileDialog, QStatusBar
from PyQt5.QtGui import QImage, QPixmap

from PyQt5.QtWidgets import QMainWindow, QFileDialog
from PyQt5.QtGui import QPixmap
from PyQt5.uic import loadUi
from pathlib import Path
import os
from Model import *



class MainLogin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_login = Ui_Form()
        self.ui_login.setupUi(self)
        
        self.ui_login.bot_cerrar.clicked.connect(lambda: self.close())
        # Login button
        self.ui_login.ingresar.clicked.connect(self.login_clicked)
    	
    def login_clicked(self):
        self.controller.handle_login()

    def connectionCtrl(self, control):
        self.controller = control



class MainInterfaz(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_menu = Ui_MainWindow()
        self.ui_menu.setupUi(self)

        # Eliminar barra y de título - opacidad
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        # SizeGrip
        self.gripSize = 10
        self.grip = QtWidgets.QSizeGrip(self)
        self.grip.resize(self.gripSize, self.gripSize)

        # Mover ventana
        self.ui_menu.frame_superior.mouseMoveEvent = self.mover_ventana

        # Acceder a las páginas
        self.ui_menu.bt_inicio.clicked.connect(lambda: self.ui_menu.stackedWidget.setCurrentWidget(self.ui_menu.page))
        self.ui_menu.bt_uno.clicked.connect(lambda: self.ui_menu.stackedWidget.setCurrentWidget(self.ui_menu.page_uno))
        self.ui_menu.bt_dos.clicked.connect(lambda: self.ui_menu.stackedWidget.setCurrentWidget(self.ui_menu.page_dos))
        self.ui_menu.bt_tres.clicked.connect(lambda: self.ui_menu.stackedWidget.setCurrentWidget(self.ui_menu.page_tres))
        self.ui_menu.bt_cuatro.clicked.connect(lambda: self.ui_menu.stackedWidget.setCurrentWidget(self.ui_menu.page_cuatro))

        # Control barra de títulos
        self.ui_menu.bt_minimizar.clicked.connect(self.control_bt_minimizar)
        self.ui_menu.bt_restaurar.clicked.connect(self.control_bt_normal)
        self.ui_menu.bt_maximizar.clicked.connect(self.control_bt_maximizar)
        self.ui_menu.bt_cerrar.clicked.connect(self.cerrar)

        self.ui_menu.bt_restaurar.hide()

        # Menu lateral
        self.ui_menu.bt_menu.clicked.connect(self.mover_menu)

        # Pushbuttons de entrada a las aplicaciones
        self.ui_menu.bot_DICOM.clicked.connect(self.bot_DICOM_clicked)
        self.ui_menu.bot_IMG.clicked.connect(self.bot_IMG_clicked)
        self.ui_menu.bot_CSV.clicked.connect(self.bot_CSV_clicked)
        self.ui_menu.bot_MAT.clicked.connect(self.bot_MAT_clicked)

    def bot_DICOM_clicked(self):
        self.controller.open_DicomViewer()
    
    def bot_IMG_clicked(self):
        self.controller.open_ImageViewer()

    def bot_CSV_clicked(self):
        self.controller.open_CSVViewer()
    
    def bot_MAT_clicked(self):
        self.controller.open_readMAT()

    def control_bt_minimizar(self):
        self.showMinimized()

    def control_bt_normal(self):
        self.showNormal()
        self.ui_menu.bt_restaurar.hide()
        self.ui_menu.bt_maximizar.show()

    def control_bt_maximizar(self):
        self.showMaximized()
        self.ui_menu.bt_maximizar.hide()
        self.ui_menu.bt_restaurar.show()
    
    def cerrar(self):
        self.controller.cerrar()
        self.close()

    def mover_menu(self):
        if True:
            width = self.ui_menu.frame_lateral.width()
            normal = 0
            if width == 0:
                extender = 200
            else:
                extender = normal
            self.animacion = QPropertyAnimation(self.ui_menu.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()

    ## SizeGrip
    def resizeEvent(self, event):
        rect = self.rect()
        self.grip.move(rect.right() - self.gripSize, rect.bottom() - self.gripSize)

    ## mover ventana
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
        if self.isMaximized() == False:
            if event.buttons() == Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

        if event.globalPos().y() <= 20:
            self.showMaximized()
        else:
            self.showNormal()

    def connectionCtrl(self, control):
        self.controller = control



class DicomViewer(QMainWindow):
    def __init__(self):
        super().__init__()

        self.current_folder_path = ''
        self.current_images = []
        self.current_index = 0
        self.ui = loadUi(r'views_files\files UI\SliderInfo.ui', self)
        self.initUI()

    def initUI(self):
        self.ui.pushButton.clicked.connect(self.loadFolder)
        self.ui.regresar.clicked.connect(self.regresar_clicked)
        self.ui.horizontalSlider.valueChanged.connect(self.updateImage)

    def regresar_clicked(self):
        self.controller.shift_mainMenu2()

    def loadFolder(self):
        folder_path = QFileDialog.getExistingDirectory(self, 'Seleccionar Carpeta')
        if folder_path:
            self.current_folder_path = folder_path
            self.loadImages()
            self.ui.horizontalSlider.setMaximum(len(self.current_images) - 1)
            self.updateImage()

    def loadImages(self):
        self.current_images = [str(file) for file in Path(self.current_folder_path).rglob('*.dcm')]

    def updateImage(self):
        if not self.current_images:
            return

        self.current_index = self.ui.horizontalSlider.value()
        image_path = self.current_images[self.current_index]

        dicom_model = DicomModel(image_path, cursor, conexion)
        dicom_model.insert_patient_data()

    
        dicom_image = dicom_model.apply_modality_lut()

        pixmap = QPixmap.fromImage(dicom_image)
        self.ui.label.setPixmap(pixmap)

        _, archivo = os.path.split(image_path)
        self.ui.Fileprueba.setText(archivo)

        info1, info2, info3, info4, info5 = dicom_model.get_patient_info()
        self.ui.Fileprueba_2.setText(info1)
        self.ui.Fileprueba_3.setText(info2)
        self.ui.Fileprueba_4.setText(info3)
        self.ui.Fileprueba_5.setText(info4)
        self.ui.Fileprueba_6.setText(info5)
    
    def connectionCtrl(self, control):
        self.controller = control


class ImageViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_img = Ui_ImageViewer()
        self.ui_img.setupUi(self)
        
        self.ui_img.abrir.clicked.connect(self.open_image)
        self.ui_img.guardar.clicked.connect(self.save_image)
        self.ui_img.regresar.clicked.connect(self.regresar_clicked)

        self.ui_img.horizontalSlider.valueChanged.connect(self.horizontalSlider_value)

        self.ui_img.apertura.clicked.connect(self.apply_operation_and_update_image(self.apertura_clicked, 'Apertura'))
        self.ui_img.cierre.clicked.connect(self.apply_operation_and_update_image(self.cierre_clicked, 'Cierre'))
        self.ui_img.dilatar.clicked.connect(self.apply_operation_and_update_image(self.dilatar_clicked, 'Dilatación'))
        self.ui_img.erosionar.clicked.connect(self.apply_operation_and_update_image(self.erosionar_clicked, 'Erosión'))
        self.ui_img.status = self.statusBar()

    def apertura_clicked(self):
        self.controller.open()

    def cierre_clicked(self):
        self.controller.close()

    def dilatar_clicked(self):
        self.controller.dilate()

    def erosionar_clicked(self):
        self.controller.erode()

    def horizontalSlider_value(self, size):
        self.controller.set_kernel_size(size)
        
    def regresar_clicked(self):
        self.controller.shift_mainMenu1()

    def open_image(self):
        options = QFileDialog.Options()
        options |= QFileDialog.ReadOnly
        file_name, _ = QFileDialog.getOpenFileName(self, "QFileDialog.getOpenFileName()",
                                                   "", "All Files (*);;JPEG (*.jpg *.jpeg);;PNG (*.png)",
                                                   options=options)
        if file_name:
            self.controller.load_image(file_name)
            self.update_image()
            self.ui_img.status.showMessage('Imagen cargada correctamente')

    def save_image(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        file_name, _ = QFileDialog.getSaveFileName(self, "QFileDialog.getSaveFileName()",
                                                   "", "JPEG (*.jpg *.jpeg);;PNG (*.png)",
                                                   options=options)
        if file_name:
            self.controller.save_image(file_name)
            self.ui_img.status.showMessage('Imagen guardada correctamente')

    def update_image(self):
        # Convertir la imagen de OpenCV a QPixmap
        height, width = self.controller.image_processor.image.shape
        bytes_per_line = width
        qt_image = QImage(self.controller.image_processor.image.data,
                          width, height, bytes_per_line, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(qt_image)

        # Actualizar el QLabel
        self.ui_img.imagen.setPixmap(pixmap)

    def apply_operation_and_update_image(self, operation, operation_name):
        def wrapper():
            operation()
            self.update_image()
            self.ui_img.status.showMessage(f'{operation_name} realizada con éxito')
        return wrapper
	
    def connectionCtrl(self, control):
        self.controller = control


from PyQt5.QtWidgets import QFileDialog, QTableWidgetItem
from PyQt5 import uic
from PyQt5.QtGui import QColor
from PyQt5.QtGui import QMovie

Ui_CSVViewer, QtBaseClass = uic.loadUiType(r'views_files\files UI\csv_window.ui')

class CSVViewer(Ui_CSVViewer, QtBaseClass):
    def __init__(self):
        super(CSVViewer, self).__init__()
        self.ui_csv = Ui_CSVViewer()
        self.ui_csv.setupUi(self)

        self.ui_csv.regresar.clicked.connect(self.regresar_clicked)
        self.ui_csv.open.clicked.connect(self.abrir_dialogo_archivo)
        self.ui_csv.show.clicked.connect(self.mostrar_tabla)
        self.ui_csv.sum.clicked.connect(self.sum_clicked)
        self.ui_csv.multiplication.clicked.connect(self.multiplication_clicked)
    
    def regresar_clicked(self):
        self.controller.shift_mainMenu3()
    
    def sum_clicked(self):
        self.ui_csv.label_4.setText(str(self.controller.sumDates()))
    
    def multiplication_clicked(self):
        self.ui_csv.label_4.setText(str(self.controller.productDates()))
    
    def get_CSV(self):
        self.CSVTools.get_CSV()

    def sumDates(self):
        self.CSVTools.sumDates()

    def productDates(self):
        self.CSVTools.productDates()
    
    def abrir_dialogo_archivo(self):
        options = QFileDialog.Options()
        options |= QFileDialog.ReadOnly

        # Abrir el diálogo de selección de archivos
        file_name, _ = QFileDialog.getOpenFileName(self, "Open CSV File", "", "CSV Files (*.csv);;All Files (*)", options=options)
        self.file_name = file_name

        if file_name:
            self.df = self.controller.load_CSV(file_name)

            # Establecer el valor inicial del QSpinBox al número de columnas
            self.ui_csv.spinBox.setValue(len(self.df.columns))
        
        self.mostrar_tabla()
        self.mostrar_grafico()
    
    def mostrar_grafico(self):
        self.controller.animation()
        movie = QMovie('animation.gif')
        self.ui_csv.label_5.setMovie(movie)
        movie.start()

    def mostrar_tabla(self):
        # Obtener el número de columnas desde el QSpinBox
        num_columnas = self.ui_csv.spinBox.value()

        # Mostrar las primeras num_columnas columnas en la tabla
        self.ui_csv.tableWidget.setColumnCount(num_columnas)
        self.ui_csv.tableWidget.setRowCount(len(self.df) + 1)  # +1 para incluir los encabezados

        # Mostrar los nombres de las columnas en la primera fila
        for col in range(num_columnas):
            header = QTableWidgetItem(self.df.columns[col])
            header.setForeground(QColor(0, 0, 0))  # Establecer color negro
            self.ui_csv.tableWidget.setHorizontalHeaderItem(col, header)

        # Mostrar los datos del DataFrame en la tabla
        for row in range(len(self.df)):
            header = QTableWidgetItem(str(self.df.index[row]))
            header.setForeground(QColor(0, 0, 0))  # Establecer color negro
            self.ui_csv.tableWidget.setVerticalHeaderItem(row, header)

            for col in range(num_columnas):
                item = QTableWidgetItem(str(self.df.iloc[row, col]))
                item.setForeground(QColor(0, 0, 0))  # Establecer color negro
                self.ui_csv.tableWidget.setItem(row, col, item)
                
    def connectionCtrl(self, control):
        self.controller = control



from PyQt5 import uic
from PyQt5.QtWidgets import QFileDialog, QMainWindow, QVBoxLayout, QMessageBox
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

class ReadMAT(QMainWindow):
    def __init__(self, width=20, height=20, dpi=100):
        super(ReadMAT, self).__init__()
        uic.loadUi(r'views_files\files UI\interfaz_mat.ui', self)
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.file_path = None
        self.setup()

    def setup(self):
        """Conecta los elementos de la interfaz con las acciones correspondientes."""
        # Conectar el botón cargar_mat con la función load_mat()
        self.cargar_mat.clicked.connect(self.load_mat)
        # Conectar el botón cerrar_mat con la función regresar_clicked()
        self.cerrar_mat.clicked.connect(self.regresar_clicked)
        # Conectar el combo_llaves con la función change_key()
        self.combo_llaves.currentTextChanged.connect(self.change_key)
        # Crear un canvas para mostrar la gráfica en el visor_mat
        self.canvas = FigureCanvas(self.fig)
        self.visor_mat.setLayout(QVBoxLayout())
        self.visor_mat.layout().addWidget(self.canvas)
        # Conectar el botón graficar con la función plot_signal()
        self.graficar.clicked.connect(self.plot_signal)
        self.combo_llaves.currentTextChanged.connect(self.change_key)
        self.combo_llaves.currentTextChanged.connect(self.main_signal)

    def load_mat(self):
        """Abre un cuadro de diálogo para seleccionar un archivo .mat y lo carga en el modelo."""
        # Abrir un cuadro de diálogo para seleccionar un archivo
        self.file_path, _ = QFileDialog.getOpenFileName(self, "Abrir archivo .mat", "", "Archivos .mat (*.mat)")
        # Si se seleccionó un archivo, cargarlo en el modelo
        if self.file_path != None:
            self.controller.load_mat(self.file_path)
            self.combo_llaves.blockSignals(True)
            self.combo_llaves.clear()
            self.combo_llaves.addItems(self.controller.get_keys())
            self.combo_llaves.blockSignals(False)
            self.main_signal()

    def main_signal(self):
        if type(self.controller.get_current_data()) == np.ndarray:
            self.fig.clf()
            self.ax = self.fig.add_subplot(111)
            self.ax.clear()
            data = self.controller.get_current_data()[0,:]
            #self.ax.plot([0, 1, 2, 3, 4], [10, 1, 20, 3, 40])
            self.ax.plot(data)
            self.canvas.draw_idle()
        
        else:
            QMessageBox.warning(self, "Error", "No se ha seleccionado un arreglo de datos. (seleccionar llave 'val')")

    def change_key(self):
        """Cambia la llave actual del modelo a la llave seleccionada en combo_llaves."""
        # Obtener la llave seleccionada
        key = self.combo_llaves.currentText()
        # Si se seleccionó una llave, establecerla como la llave actual en el modelo
        if key:
            self.controller.set_current_key(key)

    def plot_signal(self):
        """Obtiene los parámetros del canal_edit y el intervalo_edit, y grafica la señal."""
        # Obtener los parámetros del canal_edit y el intervalo_edit
        canal = self.canal_edit.text()
        intervalo = self.intervalo_edit.text()
        # Si se ingresaron los parámetros, llamar a la función plot_signal() del controlador
        if canal and intervalo:
            self.fig.clf()
            self.ax = self.fig.add_subplot(111)
            self.ax.clear()
            data = self.controller.get_current_data()[int(canal), :]
            self.ax.plot(data)
            self.canvas.draw_idle()
        else:
            QMessageBox.warning(self, "Error", "Ingresa los parámetros del canal y el intervalo.")

    def regresar_clicked(self):
        self.controller.shift_mainMenu4()
    
    def connectionCtrl(self, control):
        self.controller = control