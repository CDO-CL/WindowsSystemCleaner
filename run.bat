@echo off
echo ========================================
echo    Windows 11 System Cleaner
echo ========================================
echo.
echo Iniciando limpiador de archivos temporales...
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en PATH
    echo Por favor instala Python desde python.org
    pause
    exit /b 1
)

REM Ejecutar la aplicación
python windows_system_cleaner.py

REM Si hay error, mostrar mensaje
if errorlevel 1 (
    echo.
    echo ERROR: Hubo un problema ejecutando la aplicación
    echo Verifica que el archivo windows_system_cleaner.py existe
    pause
)
