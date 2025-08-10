# Windows 11 System Cleaner

**Limpiador de Archivos Temporales 100% Funcional para Windows 11**
**made with genspark ai by CDO**

## 🚀 Características

### ✨ Limpieza Completa
- **📁 Archivos Temporales** - Carpetas %TEMP%, Windows\Temp
- **🌐 Caché de Navegadores** - Chrome, Firefox, Edge
- **🔄 Archivos Windows Update** - Descargas de actualizaciones
- **🗑️ Archivos de Desinstalación** - Instaladores MSI, carpetas residuales
- **📋 Registros del Sistema** - Event Logs, archivos de volcado
- **♻️ Papelera de Reciclaje** - Vaciado completo
- **💾 Caché del Sistema** - Prefetch, DNS cache

### 🛡️ Seguridad
- Verificación de archivos críticos del sistema
- Confirmación antes de cada limpieza
- Limpieza selectiva por categorías
- Protección contra eliminación accidental

### 🎨 Interfaz Intuitiva
- Diseño moderno compatible con Windows 11
- Progreso visual en tiempo real
- Registro detallado de actividades
- Información del sistema en tiempo real

## 📋 Requisitos

- **Sistema Operativo:** Windows 10/11
- **Python:** 3.7+ (solo si ejecutas desde código fuente)
- **Permisos:** Administrator (recomendado para limpieza completa)

## 🚀 Instalación y Uso

### Opción 1: Ejecutar desde Python
```bash
# Clonar o descargar el archivo
python windows_system_cleaner.py
```

### Opción 2: Crear Ejecutable
```bash
# Instalar cx_Freeze
pip install cx_Freeze

# Crear ejecutable
python setup.py build

# El ejecutable estará en build/exe.win-xxx/WindowsSystemCleaner.exe
```

### Opción 3: Dependencias Opcionales
```bash
# Para mejor rendimiento (opcional)
pip install psutil
```

## 📖 Cómo Usar

1. **🔍 Escanear:** Haz clic en "Escanear Sistema"
2. **✅ Seleccionar:** Marca las categorías que deseas limpiar
3. **🧹 Limpiar:** Haz clic en "Limpiar Seleccionados"
4. **✨ ¡Listo!** Tu sistema está más limpio

## ⚠️ Notas de Seguridad

- **Ejecutar como Administrador** para acceso completo
- **Categorías marcadas con ⚠️** requieren precaución adicional
- La aplicación **NO elimina archivos críticos** del sistema
- Siempre se solicita **confirmación** antes de limpiar

## 🔧 Categorías de Limpieza

| Categoría | Seguridad | Descripción |
|-----------|-----------|-------------|
| 📁 Archivos Temporales | ✅ Seguro | Archivos temporales de usuario y sistema |
| 🌐 Caché Navegadores | ✅ Seguro | Caché de Chrome, Firefox, Edge |
| ♻️ Papelera | ✅ Seguro | Vaciado completo de papelera |
| 💾 Caché Sistema | ✅ Seguro | Prefetch, DNS cache |
| 🗑️ Desinstalación | ⚠️ Cuidado | Archivos .msp, .tmp de instaladores |
| 🔄 Windows Update | ⚠️ Cuidado | Solo carpeta Download |
| 📋 Logs Sistema | ⚠️ Cuidado | Solo archivos .log, .dmp |

## 🏗️ Arquitectura

```
windows_system_cleaner.py
├── Interfaz GUI (tkinter)
├── Funciones de Escaneo
│   ├── scan_temp_files()
│   ├── scan_browser_cache()
│   ├── scan_windows_update()
│   └── ...
├── Funciones de Limpieza
│   ├── clean_temp_files()
│   ├── safe_delete_file()
│   └── clean_directory_contents()
└── Verificaciones de Seguridad
```

## 📊 Resultados Típicos

- **Archivos Temporales:** 100MB - 2GB
- **Caché de Navegadores:** 500MB - 5GB
- **Papelera de Reciclaje:** Variable
- **Total Promedio:** 1GB - 10GB liberados

## 🤝 Contribuciones

Este es un proyecto de código abierto. Las mejoras son bienvenidas:

1. Fork del proyecto
2. Crear rama de feature
3. Commit de cambios
4. Push a la rama
5. Crear Pull Request

## 📄 Licencia

Proyecto de código abierto - Uso libre para fines personales y educativos.

## 🆘 Soporte

Si encuentras problemas:

1. Verifica que tienes permisos de administrador
2. Asegúrate de que no hay antivirus bloqueando
3. Ejecuta desde Command Prompt para ver errores
4. Verifica que las rutas de archivos existen

## 🔄 Historial de Versiones

- **v1.0.0** - Versión inicial completa
  - Interfaz gráfica completa
  - 7 categorías de limpieza
  - Verificaciones de seguridad
  - Soporte para Windows 10/11

---

**¡Mantén tu Windows 11 limpio y optimizado! 🧹✨**
