# 🩻 MediTech-Viewer — Visor de imágenes médicas DICOM

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![PyQt5](https://img.shields.io/badge/PyQt5-41CD52?style=flat&logo=qt&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat&logo=mysql&logoColor=white)

Proyecto final de **Informática II** (Bioingeniería UdeA), hecho con Juan Camilo Basante y Nicolás Vargas. Es una aplicación de escritorio con arquitectura **Modelo–Vista–Controlador** para visualizar y gestionar datos médicos.

## ✨ Funcionalidades
- **Inicio de sesión** de usuarios.
- Visor de imágenes **DICOM** con navegación por cortes y metadatos.
- Visor de imágenes PNG/JPG, archivos **.mat** (señales) y **CSV** (incluye una gráfica de dispersión 3D animada).
- Registro de estudios en una base de datos **MySQL**.
- Interfaces diseñadas en **Qt Designer**.

## 📁 Estructura
```
Model.py · View.py · Controller.py   Arquitectura MVC
views_files/                         Interfaces .ui y su código generado
images/                              Recursos gráficos
database/infodicom.sql               Esquema de la base de datos
docs/                                Manual de usuario y capturas
```

## 🚀 Uso
```bash
pip install PyQt5 pydicom matplotlib numpy pandas scipy mysql-connector-python
export DB_PASSWORD=tu_clave   # en Windows: set DB_PASSWORD=tu_clave
python Controller.py
```
Usuario demo: `admin` / `admin`.

---

Hecho por [Juan Esteban Artunduaga](https://github.com/JuanEstebanAG) · Bioingeniería, Universidad de Antioquia.
