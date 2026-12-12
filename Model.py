import os
import json
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
from PyQt5.QtGui import QImage
import scipy.io
import pydicom
from pydicom.pixel_data_handlers.util import apply_modality_lut
import numpy as np
import mysql.connector

SERVER = 'localhost'
USER = 'info2'
PASSWORD = os.getenv('DB_PASSWORD', '')
DB = 'infodicom'
conexion = mysql.connector.connect(user=USER , password=PASSWORD , host=SERVER , database=DB)
cursor = conexion.cursor()


class System():
    def __init__(self):
        self.__file = open('users.json')
        self.__data = json.load(self.__file)
        self.__users = self.__data["users"]

    def check_credentials(self, usuario_ingresado, contrasena_ingresada):

        # Validar el usuario y contraseña
        if any(usuario["user"] == usuario_ingresado and usuario["password"] == contrasena_ingresada for usuario in self.__users):
            # Inicio de sesión exitoso
            return True
        else:
            # Usuario o contraseña incorrectos
            return False


class ImageProcessor:
    def __init__(self):
        self.kernel_size = 1
        self.image = None

    def set_kernel_size(self, size):
        self.kernel_size = size

    def load_image(self, path):
        self.image = cv2.imread(path, 0)

    def save_image(self, path):
        cv2.imwrite(path, self.image)

    def erode(self):
        kernel = np.ones((self.kernel_size, self.kernel_size), np.uint8)
        self.image = cv2.erode(self.image, kernel, iterations=1)

    def dilate(self):
        kernel = np.ones((self.kernel_size, self.kernel_size), np.uint8)
        self.image = cv2.dilate(self.image, kernel, iterations=1)

    def open(self):
        kernel = np.ones((self.kernel_size, self.kernel_size), np.uint8)
        self.image = cv2.morphologyEx(self.image, cv2.MORPH_OPEN, kernel)

    def close(self):
        kernel = np.ones((self.kernel_size, self.kernel_size), np.uint8)
        self.image = cv2.morphologyEx(self.image, cv2.MORPH_CLOSE, kernel)


class DicomModel:
    def __init__(self, path, cursor, conexion):
        self.dicom = pydicom.dcmread(path)
        self.path = path
        self.cursor = cursor
        self.conexion = conexion

    def apply_modality_lut(self):
        ds = self.dicom
        imagen = apply_modality_lut(ds.pixel_array, ds)

        if imagen.dtype != np.uint8:
            imagen = (np.maximum(imagen, 0) / imagen.max()) * 255.0
            imagen = np.uint8(imagen)

        return QImage(imagen, imagen.shape[1], imagen.shape[0], QImage.Format_Grayscale8)

    def get_patient_info(self):
        ds = self.dicom
        return f'{ds.PatientName}', f'{ds.PatientID}', f'{ds.PatientSex}', f'{ds.PatientWeight}', f'{ds.Modality}'

    def insert_patient_data(self):
        patient_info = self.get_patient_info()
        insertarinfo = """
        INSERT INTO pacientes(name, ID, gender, weight, modality) 
        VALUES (%s, %s, %s, %s, %s)
        """
        self.cursor.execute(insertarinfo, patient_info)
        self.conexion.commit()


class CSVTools:
    def __init__(self):
        self.fig = plt.figure(figsize=(3, 3))
        self.ax = self.fig.add_subplot(111, projection='3d')
    
    def load_CSV(self, path):
        self.df = pd.read_csv(path)
        return self.df

    def sumDates(self):
        primera_columna_numerica = self.df.select_dtypes(include='number').iloc[:, 0]
        return primera_columna_numerica.sum()

    def productDates(self):
        primera_columna_numerica = self.df.select_dtypes(include='number').iloc[:, 0]
        return primera_columna_numerica.product()
    
    def graph_init(self): 
        self.ax.view_init(elev=20, azim=30)
        return self.ax

    # Función de actualización para cada frame de la animación del gráfico
    def update(self, frame):
        self.ax.view_init(elev=20, azim=frame)  # Cambia el ángulo de azimut para girar la figura
        return self.ax

    def crear_animacion(self):
        self.fig = plt.figure(figsize=(3, 3))
        self.ax = self.fig.add_subplot(111, projection='3d')

        self.ax.scatter(
            self.df.values[0], self.df.values[1], self.df.values[2],
            s=50, c='lightgreen',
            marker='s', edgecolor='black',
        )
        # Configuración de la animación
        ani = FuncAnimation(self.fig, self.update, frames=np.arange(0, 360, 2), init_func=self.graph_init, blit=False)

        # Guardar la animación como un archivo GIF
        ani.save('animation.gif', writer='imagemagick', fps=30)



class MATProcessor:
    def __init__(self):
        self.mat_file = None
        self.keys = None
        self.current_key = None
        self.current_data = None

    def load_mat(self, file_path):
        """Carga un archivo .mat y almacena las llaves."""
        self.mat_file = scipy.io.loadmat(file_path)
        self.keys = self.mat_file.keys()

    def get_keys(self):
        """Devuelve las llaves del archivo .mat cargado."""
        return self.keys

    def set_current_key(self, key):
        """Establece la llave actual y carga los datos correspondientes."""

        if key in self.keys:
            self.current_key = key
            self.current_data = self.mat_file[key]
        else:
            raise ValueError("La llave proporcionada no existe en el archivo .mat.")

    def get_current_data(self):
        """Devuelve los datos correspondientes a la llave actual."""
        return self.current_data