import tkinter as tk
from tkinter import filedialog, messagebox
import os
import subprocess
import shutil
from .utils import load_config, get_download_filename

class XLSXProcessorApp:
    def __init__(self, root, on_close_callback):
        self.root = root
        self.root.title("Procesador de Archivos XLSX")
        self.root.geometry("600x250")
        self.on_close_callback = on_close_callback
        
        # Cargar configuración
        self.config = load_config()
        self.bat_path = self.config["bat_path"]
        self.destination_path = self.config["destination_path"]
        self.processed_file = None
        
        # Configurar cierre de ventana
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        self.create_widgets()
    
    def on_close(self):
        """Manejar el cierre de la ventana"""
        self.root.destroy()
        self.on_close_callback()
    
    def create_widgets(self):
        # Botón para seleccionar archivo
        self.btn_select = tk.Button(
            self.root, 
            text="1. Seleccionar Archivo XLSX", 
            command=self.select_file,
            bg="lightblue",
            font=("Arial", 12),
            height=2,
            width=25
        )
        self.btn_select.pack(pady=10)
        
        # Botón para ejecutar BAT
        self.btn_execute = tk.Button(
            self.root, 
            text="2. Ejecutar Validación BAT", 
            command=self.execute_bat,
            bg="lightgreen",
            font=("Arial", 12),
            height=2,
            width=25,
            state="disabled"
        )
        self.btn_execute.pack(pady=10)
        
        # Botón para descargar archivo transformado
        self.btn_download = tk.Button(
            self.root, 
            text="3. Descargar Archivo Transformado", 
            command=self.download_file,
            bg="orange",
            font=("Arial", 12),
            height=2,
            width=25,
            state="disabled"
        )
        self.btn_download.pack(pady=10)
        
        # Etiqueta de estado
        self.status_label = tk.Label(
            self.root, 
            text="Seleccione un archivo XLSX para comenzar",
            font=("Arial", 10),
            fg="blue",
            wraplength=500
        )
        self.status_label.pack(pady=10)
    
    def select_file(self):
        try:
            file_path = filedialog.askopenfilename(
                title="Seleccionar archivo XLSX",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )
            
            if file_path:
                # Guardar la ruta original para la descarga
                self.original_path = file_path
                
                # Copiar el archivo a la ruta destino
                shutil.copy2(file_path, self.destination_path)
                
                self.status_label.config(
                    text=f"Archivo copiado: {os.path.basename(file_path)}\nListo para ejecutar validación", 
                    fg="green"
                )
                self.btn_execute.config(state="normal")
                self.btn_download.config(state="disabled")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al copiar archivo: {str(e)}")
            self.status_label.config(text="Error al procesar archivo", fg="red")
    
    def execute_bat(self):
        try:
            if not os.path.exists(self.bat_path):
                messagebox.showerror("Error", f"No se encuentra el archivo BAT:\n{self.bat_path}")
                return
            
            # Verificar que el archivo destino existe
            if not os.path.exists(self.destination_path):
                messagebox.showerror("Error", "No se encuentra el archivo en la ruta destino")
                return
            
            # Ejecutar el archivo BAT
            self.status_label.config(text="Ejecutando validación BAT...", fg="orange")
            self.root.update()  # Actualizar la interfaz
            
            subprocess.run(self.bat_path, shell=True)
            
            # Verificar que el archivo modificado existe
            if os.path.exists(self.destination_path):
                self.processed_file = self.destination_path
                self.status_label.config(
                    text="✅ Validación completada!\nAhora puede descargar el archivo transformado", 
                    fg="darkgreen"
                )
                self.btn_download.config(state="normal")
                messagebox.showinfo("Éxito", "Validación CAMDIR ejecutada correctamente!")
            else:
                messagebox.showerror("Error", "El archivo procesado no se encuentra")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al ejecutar BAT: {str(e)}")
            self.status_label.config(text="Error al ejecutar BAT", fg="red")
    
    def download_file(self):
        try:
            if not self.processed_file or not os.path.exists(self.processed_file):
                messagebox.showerror("Error", "No hay archivo transformado disponible")
                return
            
            # Crear nombre sugerido para la descarga
            suggested_name = get_download_filename(self.original_path)
            
            # Pedir al usuario donde guardar el archivo transformado
            download_path = filedialog.asksaveasfilename(
                title="Guardar archivo transformado",
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile=suggested_name
            )
            
            if download_path:
                # Copiar el archivo transformado a la ubicación elegida
                shutil.copy2(self.processed_file, download_path)
                
                self.status_label.config(
                    text=f"✅ Archivo descargado: {os.path.basename(download_path)}", 
                    fg="purple"
                )
                messagebox.showinfo("Éxito", f"Archivo transformado guardado en:\n{download_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al descargar archivo: {str(e)}")
            self.status_label.config(text="Error al descargar archivo", fg="red")