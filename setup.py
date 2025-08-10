"""
Setup script para crear ejecutable Windows del System Cleaner
Uso: python setup.py build
"""

import sys
from cx_Freeze import setup, Executable

# Dependencias para incluir
build_exe_options = {
    "packages": ["tkinter", "os", "shutil", "tempfile", "threading", "time", "pathlib", "platform"],
    "excludes": ["matplotlib", "numpy", "scipy"],  # Excluir bibliotecas no necesarias
    "include_files": [],
    "optimize": 2
}

# Configuración del ejecutable
executables = [
    Executable(
        "windows_system_cleaner.py",
        base="Win32GUI",  # Para aplicaciones GUI sin consola
        target_name="WindowsSystemCleaner.exe",
        icon=None  # Puedes agregar un archivo .ico aquí
    )
]

setup(
    name="Windows System Cleaner",
    version="1.0.0",
    description="Limpiador de archivos temporales para Windows 11",
    author="Sistema AI",
    options={"build_exe": build_exe_options},
    executables=executables
)
