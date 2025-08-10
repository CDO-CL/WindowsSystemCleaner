#!/usr/bin/env python3
"""
Windows 11 System Cleaner - Limpiador de Archivos Temporales
Aplicación de escritorio 100% funcional para limpiar archivos temporales
Autor: Sistema AI - Creado para optimizar Windows 11
Versión: 1.0
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os
import shutil
import tempfile
import threading
import time
from pathlib import Path
import platform

# Intentar importar psutil, si no está disponible, usar funciones básicas
try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

# Verificar sistema operativo
is_windows = platform.system() == 'Windows'

# Funciones de utilidad para obtener información del disco
def get_disk_usage_fallback(path):
    """Obtener uso del disco sin psutil"""
    if is_windows:
        import ctypes
        free_bytes = ctypes.c_ulonglong(0)
        total_bytes = ctypes.c_ulonglong(0)
        ctypes.windll.kernel32.GetDiskFreeSpaceExW(
            ctypes.c_wchar_p(path),
            ctypes.pointer(free_bytes),
            ctypes.pointer(total_bytes),
            None
        )
        return total_bytes.value, free_bytes.value
    else:
        stat = os.statvfs(path)
        total = stat.f_frsize * stat.f_blocks
        free = stat.f_frsize * stat.f_bavail
        return total, free

def get_directory_size(path):
    """Calcular el tamaño total de un directorio"""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                except (OSError, FileNotFoundError):
                    continue
    except (OSError, PermissionError):
        pass
    return total_size

# Funciones de escaneo
def scan_temp_files():
    """Escanear archivos temporales"""
    temp_paths = []
    total_size = 0

    # Carpetas temporales del usuario
    user_temp = tempfile.gettempdir()
    if os.path.exists(user_temp):
        temp_paths.append(user_temp)

    # Carpetas temporales adicionales en Windows
    if is_windows:
        windows_temp_paths = [
            os.path.expandvars(r'%WINDIR%\Temp'),
            os.path.expandvars(r'%LOCALAPPDATA%\Temp'),
            os.path.expandvars(r'%APPDATA%\Local\Temp')
        ]

        for path in windows_temp_paths:
            if os.path.exists(path) and path not in temp_paths:
                temp_paths.append(path)

    # Calcular tamaño total
    for path in temp_paths:
        try:
            size = get_directory_size(path)
            total_size += size
        except Exception:
            continue

    return temp_paths, total_size

def scan_browser_cache():
    """Escanear caché de navegadores"""
    cache_paths = []
    total_size = 0

    if is_windows:
        # Chrome
        chrome_cache = os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\User Data\Default\Cache')
        if os.path.exists(chrome_cache):
            cache_paths.append(chrome_cache)

        # Firefox
        firefox_profiles = os.path.expandvars(r'%APPDATA%\Mozilla\Firefox\Profiles')
        if os.path.exists(firefox_profiles):
            try:
                for profile in os.listdir(firefox_profiles):
                    cache_path = os.path.join(firefox_profiles, profile, 'cache2')
                    if os.path.exists(cache_path):
                        cache_paths.append(cache_path)
            except Exception:
                pass

        # Edge
        edge_cache = os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Edge\User Data\Default\Cache')
        if os.path.exists(edge_cache):
            cache_paths.append(edge_cache)

    # Calcular tamaño total
    for path in cache_paths:
        try:
            size = get_directory_size(path)
            total_size += size
        except Exception:
            continue

    return cache_paths, total_size

def scan_windows_update():
    """Escanear archivos de Windows Update"""
    update_paths = []
    total_size = 0

    if is_windows:
        update_locations = [
            os.path.expandvars(r'%WINDIR%\SoftwareDistribution\Download'),
            os.path.expandvars(r'%WINDIR%\Logs'),
            os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\INetCache')
        ]

        for path in update_locations:
            if os.path.exists(path):
                update_paths.append(path)
                try:
                    size = get_directory_size(path)
                    total_size += size
                except Exception:
                    continue

    return update_paths, total_size

def scan_uninstall_files():
    """Escanear archivos de desinstalación"""
    uninstall_paths = []
    total_size = 0

    if is_windows:
        uninstall_locations = [
            os.path.expandvars(r'%WINDIR%\Installer'),
            os.path.expandvars(r'%WINDIR%\Downloaded Program Files'),
            os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\INetCache')
        ]

        for path in uninstall_locations:
            if os.path.exists(path):
                uninstall_paths.append(path)
                try:
                    size = get_directory_size(path)
                    total_size += size
                except Exception:
                    continue

    return uninstall_paths, total_size

def scan_system_logs():
    """Escanear registros del sistema"""  
    log_paths = []
    total_size = 0

    if is_windows:
        log_locations = [
            os.path.expandvars(r'%WINDIR%\Logs'),
            os.path.expandvars(r'%WINDIR%\Debug'),
            os.path.expandvars(r'%WINDIR%\Minidump'),
            os.path.expandvars(r'%LOCALAPPDATA%\CrashDumps')
        ]

        for path in log_locations:
            if os.path.exists(path):
                log_paths.append(path)
                try:
                    size = get_directory_size(path)
                    total_size += size
                except Exception:
                    continue

    return log_paths, total_size

def scan_recycle_bin():
    """Escanear papelera de reciclaje"""
    recycle_paths = []
    total_size = 0

    if is_windows:
        # Papelera de reciclaje para todas las unidades
        for drive in ['C', 'D', 'E', 'F']:
            recycle_path = f'{drive}:\\$Recycle.Bin'
            if os.path.exists(recycle_path):
                recycle_paths.append(recycle_path)
                try:
                    size = get_directory_size(recycle_path)
                    total_size += size
                except Exception:
                    continue

    return recycle_paths, total_size

def scan_system_cache():
    """Escanear caché del sistema"""
    cache_paths = []
    total_size = 0

    if is_windows:
        cache_locations = [
            os.path.expandvars(r'%WINDIR%\Prefetch'),
            os.path.expandvars(r'%WINDIR%\System32\config\systemprofile\AppData\Local\Microsoft\Windows\INetCache'),
            os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\WebCache')
        ]

        for path in cache_locations:
            if os.path.exists(path):
                cache_paths.append(path)
                try:
                    size = get_directory_size(path)
                    total_size += size
                except Exception:
                    continue

    return cache_paths, total_size

# Funciones de limpieza
def safe_delete_file(filepath):
    """Eliminar un archivo de forma segura"""
    try:
        # Verificar que el archivo existe
        if not os.path.exists(filepath):
            return True

        # Verificar que no es un archivo crítico del sistema
        critical_files = [
            'ntuser.dat', 'system32', 'boot.ini', 'pagefile.sys',
            'hiberfil.sys', 'swapfile.sys'
        ]

        filename = os.path.basename(filepath).lower()
        if any(critical in filename for critical in critical_files):
            return False

        # Intentar eliminar el archivo
        if os.path.isfile(filepath):
            os.remove(filepath)
        elif os.path.isdir(filepath):
            shutil.rmtree(filepath, ignore_errors=True)

        return True

    except (OSError, PermissionError, FileNotFoundError):
        return False

def clean_directory_contents(directory_path, preserve_directory=True):
    """Limpiar el contenido de un directorio"""
    deleted_count = 0
    deleted_size = 0

    try:
        if not os.path.exists(directory_path):
            return deleted_count, deleted_size

        for root, dirs, files in os.walk(directory_path, topdown=False):
            # Eliminar archivos
            for file in files:
                filepath = os.path.join(root, file)
                try:
                    file_size = os.path.getsize(filepath)
                    if safe_delete_file(filepath):
                        deleted_count += 1
                        deleted_size += file_size
                except Exception:
                    continue

            # Eliminar directorios vacíos (excepto el directorio raíz si preserve_directory es True)
            for dir in dirs:
                dirpath = os.path.join(root, dir)
                try:
                    if dirpath != directory_path or not preserve_directory:
                        os.rmdir(dirpath)
                except OSError:
                    # Directorio no vacío o sin permisos
                    pass

        # Si no preservamos el directorio, intentar eliminarlo
        if not preserve_directory:
            try:
                os.rmdir(directory_path)
            except OSError:
                pass

    except Exception:
        pass

    return deleted_count, deleted_size

def clean_temp_files(paths):
    """Limpiar archivos temporales"""
    total_deleted = 0
    total_size = 0

    for path in paths:
        if os.path.exists(path):
            count, size = clean_directory_contents(path, preserve_directory=True)
            total_deleted += count
            total_size += size

    return total_deleted, total_size

def clean_browser_cache(paths):
    """Limpiar caché de navegadores"""
    total_deleted = 0
    total_size = 0

    for path in paths:
        if os.path.exists(path):
            count, size = clean_directory_contents(path, preserve_directory=True)
            total_deleted += count
            total_size += size

    return total_deleted, total_size

def clean_windows_update(paths):
    """Limpiar archivos de Windows Update"""
    total_deleted = 0
    total_size = 0

    # Solo limpiar si el usuario está seguro (categoría marcada como peligrosa)
    for path in paths:
        if os.path.exists(path) and 'Download' in path:
            # Solo limpiar la carpeta Download de SoftwareDistribution
            count, size = clean_directory_contents(path, preserve_directory=True)
            total_deleted += count
            total_size += size

    return total_deleted, total_size

# Clase principal de la aplicación
class WindowsSystemCleaner:
    def __init__(self, root):
        self.root = root
        self.root.title("Windows 11 System Cleaner - Limpiador de Archivos Temporales")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')

        # Variables de control
        self.cleaning_categories = {
            'temp_files': tk.BooleanVar(value=True),
            'browser_cache': tk.BooleanVar(value=True),
            'windows_update': tk.BooleanVar(value=False),  # Más cauteloso por defecto
            'uninstall_files': tk.BooleanVar(value=True),
            'system_logs': tk.BooleanVar(value=False),  # Más cauteloso por defecto
            'recycle_bin': tk.BooleanVar(value=True),
            'system_cache': tk.BooleanVar(value=True)
        }

        self.scan_results = {}
        self.total_size = 0
        self.scanning = False
        self.cleaning = False

        # Diccionario de funciones de escaneo
        self.scan_functions = {
            'temp_files': scan_temp_files,
            'browser_cache': scan_browser_cache,
            'windows_update': scan_windows_update,
            'uninstall_files': scan_uninstall_files,
            'system_logs': scan_system_logs,
            'recycle_bin': scan_recycle_bin,
            'system_cache': scan_system_cache
        }

        # Diccionario de funciones de limpieza
        self.clean_functions = {
            'temp_files': clean_temp_files,
            'browser_cache': clean_browser_cache,
            'windows_update': clean_windows_update,
            'uninstall_files': clean_temp_files,  # Usar función genérica
            'system_logs': clean_temp_files,      # Usar función genérica
            'recycle_bin': clean_temp_files,      # Usar función genérica
            'system_cache': clean_temp_files      # Usar función genérica
        }

        self.setup_ui()

    def setup_ui(self):
        # Estilo Windows 11
        style = ttk.Style()
        try:
            style.theme_use('winnative' if is_windows else 'clam')
        except:
            style.theme_use('clam')

        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurar expansión
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Título
        title_label = ttk.Label(main_frame, text="🧹 Windows System Cleaner", 
                               font=('Segoe UI', 24, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky=tk.W)

        # Frame izquierdo - Categorías
        left_frame = ttk.LabelFrame(main_frame, text="Categorías de Limpieza", padding="15")
        left_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))

        # Categorías de limpieza
        categories = [
            ('temp_files', '📁 Archivos Temporales', 'Carpetas %TEMP%, /tmp'),
            ('browser_cache', '🌐 Caché de Navegadores', 'Chrome, Firefox, Edge'),
            ('windows_update', '🔄 Archivos Windows Update', '⚠️ Descargas de actualizaciones'),
            ('uninstall_files', '🗑️ Archivos de Desinstalación', 'Instaladores, carpetas residuales'),
            ('system_logs', '📋 Registros del Sistema', '⚠️ Event Logs, archivos de volcado'),
            ('recycle_bin', '♻️ Papelera de Reciclaje', 'Vaciar completamente'),
            ('system_cache', '💾 Caché del Sistema', 'Prefetch, DNS cache')
        ]

        self.category_labels = {}
        for i, (key, name, desc) in enumerate(categories):
            frame = ttk.Frame(left_frame)
            frame.grid(row=i, column=0, sticky=(tk.W, tk.E), pady=5)

            cb = ttk.Checkbutton(frame, text=name, variable=self.cleaning_categories[key])
            cb.grid(row=0, column=0, sticky=tk.W)

            desc_label = ttk.Label(frame, text=desc, font=('Segoe UI', 8), foreground='gray')
            desc_label.grid(row=1, column=0, sticky=tk.W, padx=(20, 0))

            # Label para mostrar tamaño encontrado
            size_label = ttk.Label(frame, text="", font=('Segoe UI', 8, 'bold'), foreground='blue')
            size_label.grid(row=0, column=1, sticky=tk.E)
            self.category_labels[key] = size_label

        # Frame derecho - Acciones y resultados
        right_frame = ttk.Frame(main_frame)
        right_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(10, 0))

        # Botones de acción
        button_frame = ttk.Frame(right_frame)
        button_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))

        self.scan_btn = ttk.Button(button_frame, text="🔍 Escanear Sistema", 
                                  command=self.start_scan)
        self.scan_btn.grid(row=0, column=0, padx=(0, 10), sticky=(tk.W, tk.E))

        self.clean_btn = ttk.Button(button_frame, text="🧹 Limpiar Seleccionados", 
                                   command=self.start_cleaning, state='disabled')
        self.clean_btn.grid(row=0, column=1, sticky=(tk.W, tk.E))

        # Información del sistema
        info_frame = ttk.LabelFrame(right_frame, text="Información del Sistema", padding="10")
        info_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 20))

        # Espacio libre en disco
        try:
            disk_path = 'C:\\' if is_windows else '/'
            if HAS_PSUTIL:
                disk_usage = psutil.disk_usage(disk_path)
                free_gb = disk_usage.free / (1024**3)
                total_gb = disk_usage.total / (1024**3)
            else:
                total_bytes, free_bytes = get_disk_usage_fallback(disk_path)
                free_gb = free_bytes / (1024**3)
                total_gb = total_bytes / (1024**3)

            disk_info = f"💾 Disco: {free_gb:.1f} GB libres de {total_gb:.1f} GB"
            ttk.Label(info_frame, text=disk_info).grid(row=0, column=0, sticky=tk.W)
        except Exception as e:
            ttk.Label(info_frame, text=f"💾 Error obteniendo info del disco").grid(row=0, column=0, sticky=tk.W)

        # Label para espacio recuperable
        self.recoverable_label = ttk.Label(info_frame, text="📊 Espacio recuperable: Ejecutar escaneo", 
                                          font=('Segoe UI', 10, 'bold'), foreground='green')
        self.recoverable_label.grid(row=1, column=0, sticky=tk.W, pady=(10, 0))

        # Barra de progreso
        self.progress = ttk.Progressbar(right_frame, mode='indeterminate')
        self.progress.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Área de log
        log_frame = ttk.LabelFrame(right_frame, text="Registro de Actividad", padding="10")
        log_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, font=('Consolas', 9))
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurar expansión de columnas
        main_frame.columnconfigure(1, weight=1)
        right_frame.rowconfigure(3, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)

        self.log("✅ Sistema iniciado. Listo para escanear archivos temporales.")
        self.log(f"🖥️ Sistema operativo detectado: {platform.system()}")

    def log(self, message):
        """Agregar mensaje al log con timestamp"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    def format_size(self, size_bytes):
        """Convertir bytes a formato legible"""
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024**2:
            return f"{size_bytes/1024:.1f} KB"
        elif size_bytes < 1024**3:
            return f"{size_bytes/(1024**2):.1f} MB"
        else:
            return f"{size_bytes/(1024**3):.2f} GB"

    def start_scan(self):
        """Iniciar escaneo del sistema"""
        if self.scanning:
            return

        self.scanning = True
        self.scan_btn.config(state='disabled')
        self.clean_btn.config(state='disabled')
        self.progress.start()

        # Limpiar resultados anteriores
        self.scan_results = {}
        self.total_size = 0

        # Limpiar labels de tamaño
        for label in self.category_labels.values():
            label.config(text="")

        self.log("🔍 Iniciando escaneo completo del sistema...")

        # Ejecutar escaneo en hilo separado
        scan_thread = threading.Thread(target=self.perform_scan)
        scan_thread.daemon = True
        scan_thread.start()

    def perform_scan(self):
        """Realizar el escaneo real"""
        total_found = 0

        for category, scan_func in self.scan_functions.items():
            try:
                self.log(f"📂 Escaneando {category.replace('_', ' ').title()}...")

                paths, size = scan_func()
                self.scan_results[category] = {
                    'paths': paths,
                    'size': size
                }
                total_found += size

                # Actualizar UI en el hilo principal
                self.root.after(0, self.update_category_size, category, size)

                self.log(f"✅ {category.replace('_', ' ').title()}: {self.format_size(size)} encontrados")

            except Exception as e:
                self.log(f"❌ Error escaneando {category}: {str(e)}")
                self.scan_results[category] = {'paths': [], 'size': 0}

        self.total_size = total_found

        # Finalizar escaneo en el hilo principal
        self.root.after(0, self.finish_scan)

    def update_category_size(self, category, size):
        """Actualizar el tamaño mostrado para una categoría"""
        if size > 0:
            self.category_labels[category].config(text=self.format_size(size))
        else:
            self.category_labels[category].config(text="0 B")

    def finish_scan(self):
        """Finalizar el proceso de escaneo"""
        self.progress.stop()
        self.scanning = False
        self.scan_btn.config(state='normal')

        if self.total_size > 0:
            self.clean_btn.config(state='normal')

        self.recoverable_label.config(text=f"📊 Espacio recuperable: {self.format_size(self.total_size)}")
        self.log(f"🎉 Escaneo completado. Total encontrado: {self.format_size(self.total_size)}")

    def start_cleaning(self):
        """Iniciar proceso de limpieza"""
        if self.cleaning or not self.scan_results:
            return

        # Verificar qué categorías están seleccionadas
        selected_categories = []
        for category, var in self.cleaning_categories.items():
            if var.get() and category in self.scan_results:
                selected_categories.append(category)

        if not selected_categories:
            messagebox.showwarning("Advertencia", "No hay categorías seleccionadas para limpiar.")
            return

        # Confirmar limpieza
        total_to_clean = sum(self.scan_results[cat]['size'] for cat in selected_categories)

        message = f"¿Está seguro de que desea limpiar las categorías seleccionadas?\n\n"
        message += f"Espacio a liberar: {self.format_size(total_to_clean)}\n\n"
        message += "Categorías seleccionadas:\n"

        for category in selected_categories:
            cat_name = category.replace('_', ' ').title()
            cat_size = self.format_size(self.scan_results[category]['size'])
            message += f"• {cat_name}: {cat_size}\n"

        if messagebox.askyesno("Confirmar Limpieza", message):
            self.perform_cleaning(selected_categories)

    def perform_cleaning(self, categories):
        """Realizar la limpieza real"""
        self.cleaning = True
        self.scan_btn.config(state='disabled')
        self.clean_btn.config(state='disabled')
        self.progress.start()

        self.log("🧹 Iniciando proceso de limpieza...")

        # Ejecutar limpieza en hilo separado
        clean_thread = threading.Thread(target=self.execute_cleaning, args=(categories,))
        clean_thread.daemon = True
        clean_thread.start()

    def execute_cleaning(self, categories):
        """Ejecutar la limpieza real"""
        total_deleted_files = 0
        total_freed_space = 0

        for category in categories:
            try:
                self.log(f"🗑️ Limpiando {category.replace('_', ' ').title()}...")

                paths = self.scan_results[category]['paths']
                clean_func = self.clean_functions[category]

                deleted_count, freed_size = clean_func(paths)

                total_deleted_files += deleted_count
                total_freed_space += freed_size

                self.log(f"✅ {category.replace('_', ' ').title()}: {deleted_count} archivos, {self.format_size(freed_size)} liberados")

                # Actualizar el tamaño mostrado
                remaining_size = max(0, self.scan_results[category]['size'] - freed_size)
                self.root.after(0, self.update_category_size, category, remaining_size)

            except Exception as e:
                self.log(f"❌ Error limpiando {category}: {str(e)}")

        # Finalizar limpieza en el hilo principal
        self.root.after(0, self.finish_cleaning, total_deleted_files, total_freed_space)

    def finish_cleaning(self, deleted_files, freed_space):
        """Finalizar el proceso de limpieza"""
        self.progress.stop()
        self.cleaning = False
        self.scan_btn.config(state='normal')

        # Actualizar espacio total recuperable
        self.total_size = max(0, self.total_size - freed_space)
        self.recoverable_label.config(text=f"📊 Espacio recuperable: {self.format_size(self.total_size)}")

        if self.total_size > 0:
            self.clean_btn.config(state='normal')

        self.log(f"🎉 Limpieza completada!")
        self.log(f"📁 Archivos eliminados: {deleted_files}")
        self.log(f"💾 Espacio liberado: {self.format_size(freed_space)}")

        # Mostrar mensaje de éxito
        messagebox.showinfo("Limpieza Completada", 
                          f"Limpieza completada exitosamente!\n\n"
                          f"Archivos eliminados: {deleted_files}\n"
                          f"Espacio liberado: {self.format_size(freed_space)}")

def main():
    """Función principal"""
    root = tk.Tk()
    app = WindowsSystemCleaner(root)

    # Configurar el comportamiento de cierre
    def on_closing():
        if messagebox.askokcancel("Salir", "¿Desea cerrar el limpiador de archivos?"):
            root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)

    # Centrar la ventana
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")

    root.mainloop()

if __name__ == "__main__":
    main()
