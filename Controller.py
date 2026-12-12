import json
import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5 import QtWidgets, uic
from PyQt5.QtGui import QIntValidator, QRegExpValidator
from PyQt5.QtCore import Qt,QRegExp
from PyQt5.QtWidgets import QApplication, QMainWindow, QDialog, QMessageBox
import mysql.connector

# Model
from Model import System, ImageProcessor, DicomModel, CSVTools, MATProcessor
# View
from View import MainLogin, MainInterfaz, DicomViewer, ImageViewer, CSVViewer, ReadMAT

class comunication(object):
    def __init__(self):
        self.__app = QApplication(sys.argv)
        # View
        self.__login = MainLogin()
        self.__menu = MainInterfaz()
        self.__DicomViewer = DicomViewer()
        self.__ImageViewer = ImageViewer()
        self.__CSVViewer = CSVViewer()
        self.__readMAT = ReadMAT()
        
        # Model
        self.__system = System()
        self.__imageProcessor = ImageProcessor()
        self.__DicomModel = None #DicomModel() ################################################################
        self.__CSVTools = CSVTools()
        self.__MATProcessor = MATProcessor()
        
        # Connections
        self.controller = Ctrl(self.__system,
                               self.__imageProcessor,
                               self.__DicomModel,
                               self.__CSVTools,
                               self.__MATProcessor,
                               self.__login,
                               self.__menu,
                               self.__DicomViewer,
                               self.__ImageViewer,
                               self.__CSVViewer,
                               self.__readMAT)
        
        self.__login.connectionCtrl(self.controller)
        self.__menu.connectionCtrl(self.controller)
        self.__DicomViewer.connectionCtrl(self.controller)
        self.__ImageViewer.connectionCtrl(self.controller)
        self.__CSVViewer.connectionCtrl(self.controller)
        self.__readMAT.connectionCtrl(self.controller)

    def main(self):
        self.__login.show()
        sys.exit(self.__app.exec_())
        

class Ctrl(object):  
    def __init__ (self,
                  system,
                  imageProcessor,
                  DicomModel,
                  CSVTools,
                  MATProcessor, 
                  mainLogin, 
                  mainInterfaz,
                  DicomViewer,
                  ImageViewer,
                  CSVViewer,
                  readMAT):
        # View
        self.__login = mainLogin
        self.__menu = mainInterfaz
        self.__DicomViewer = DicomViewer
        self.__ImageViewer = ImageViewer
        self.__CSVViewer = CSVViewer
        self.__readMAT = readMAT    
        # Model
        self.__system = system
        self.__dicom_model = DicomModel
        self.image_processor = imageProcessor
        self.__CSVTools = CSVTools
        self.__MATProcessor = MATProcessor
    
    # Ventana de login

    def handle_login(self):
        # Inputs
        username = self.__login.ui_login.usuario.text()
        password = self.__login.ui_login.contrasena.text()
        # Check credentials and shift views
        if self.__system.check_credentials(username, password):
            self.__login.hide()
            self.__menu.show()
        else:
            QMessageBox.warning(self.__login, 'Error', 'Usuario o contraseña incorrectos.')
    
    # Menú principal
    def open_DicomViewer(self):
        self.__menu.hide()
        self.__DicomViewer.show()

    def open_ImageViewer(self):
        self.__menu.hide()
        self.__ImageViewer.show()
    
    def open_CSVViewer(self):
        self.__menu.hide()
        self.__CSVViewer.show()
    
    def open_readMAT(self):
        self.__menu.hide()
        self.__readMAT.show()
    
    def cerrar(self):
        QMessageBox.warning(self.__menu, 'Salida segura',"Gracias por preferirnos, hasta pronto.")

    # Funciones ventana de Dicom
    '''Con el único propósito de respetar el MVC, tengo que hacer el arreglo de toda la logica del modelo de la ventana dicom'''
    # def insert_patient_data(self, path):
    #     self.__dicom_model.insert_patient_data(path)

    # def apply_modality_lut(self, path):
    #     self.__dicom_model.apply_modality_lut(path)
    
    # def get_patient_info(self, path):
    #     self.__dicom_model.get_patient_info(path)

    # Funciones ventana de PNG JPG

    def set_kernel_size(self, size):
        self.image_processor.set_kernel_size(size)

    def load_image(self, path):
        self.image_processor.load_image(path)

    def save_image(self, path):
        self.image_processor.save_image(path)

    def erode(self):
        self.image_processor.erode()

    def dilate(self):
        self.image_processor.dilate()

    def open(self):
        self.image_processor.open()

    def close(self):
        self.image_processor.close()
    
    # Funciones ventana de CSV

    def load_CSV(self, path):
        return self.__CSVTools.load_CSV(path)

    def sumDates(self):
        return self.__CSVTools.sumDates()

    def productDates(self):
        return self.__CSVTools.productDates()
    
    def animation(self):
        self.__CSVTools.crear_animacion()
    
    # Funciones de la vista de MAT

    def load_mat(self, file_path):
        self.__MATProcessor.load_mat(file_path)

    def get_keys(self):
        """Obtiene las llaves del archivo .mat cargado."""
        return self.__MATProcessor.get_keys()

    def set_current_key(self, key):
        """Establece la llave actual."""
        self.__MATProcessor.set_current_key(key)

    def get_current_data(self):
        """Obtiene los datos correspondientes a la llave actual."""
        return self.__MATProcessor.get_current_data()

    def plot_signal(self):
        pass
    
    # Funciones de regreso

    def shift_mainMenu2(self):
        self.__DicomViewer.hide()
        self.__menu.show()
    
    def shift_mainMenu1(self):
        self.__ImageViewer.hide()
        self.__menu.show()
    
    def shift_mainMenu3(self):
        self.__CSVViewer.hide()
        self.__menu.show()
    
    def shift_mainMenu4(self):
        self.__readMAT.hide()
        self.__menu.show()

if __name__ == "__main__":
    control = comunication()
    control.main()
