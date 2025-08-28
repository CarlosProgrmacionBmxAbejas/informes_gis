import tkinter as tk
from tkinter import filedialog, messagebox
import os
import subprocess
import shutil
from .utils import load_config, get_download_filename

class CAMIndirectaProcessorApp:
    def __init__(self, root, on_close_callback):
        self.root = root
        self.root.title("Procesador de Archivos XLSX - CAM Indirecta")
        self.root.geometry("600x300")
        self.on_close_callback = on_close_callback
        
        # Cargar configuración
        self.config = load_config()
        self.bat_path = self.config["bat_path_indirecta"]
        self.destination_path = self.config["destination_path_indirecta"]
        self.python_script = self.config["python_script_indirecta"]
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
        
        # Botón para ejecutar script Python (para indirecta)
        self.btn_execute_python = tk.Button(
            self.root, 
            text="2. Ejecutar Procesamiento Python", 
            command=self.execute_python_script,
            bg="lightgreen",
            font=("Arial", 12),
            height=2,
            width=25,
            state="disabled"
        )
        self.btn_execute_python.pack(pady=10)
        
        # Botón para ejecutar BAT
        self.btn_execute_bat = tk.Button(
            self.root, 
            text="3. Ejecutar Validación BAT", 
            command=self.execute_bat,
            bg="orange",
            font=("Arial", 12),
            height=2,
            width=25,
            state="disabled"
        )
        self.btn_execute_bat.pack(pady=10)
        
        # Botón para descargar archivo transformado
        self.btn_download = tk.Button(
            self.root, 
            text="4. Descargar Archivo Transformado", 
            command=self.download_file,
            bg="lightcoral",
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
                    text=f"Archivo copiado: {os.path.basename(file_path)}\nListo para ejecutar procesamiento", 
                    fg="green"
                )
                self.btn_execute_python.config(state="normal")
                self.btn_download.config(state="disabled")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al copiar archivo: {str(e)}")
            self.status_label.config(text="Error al procesar archivo", fg="red")
    
    def execute_python_script(self):
        try:
            if not os.path.exists(self.python_script):
                messagebox.showerror("Error", f"No se encuentra el script Python:\n{self.python_script}")
                return
            
            # Verificar que el archivo destino existe
            if not os.path.exists(self.destination_path):
                messagebox.showerror("Error", "No se encuentra el archivo en la ruta destino")
                return
            
            # Ejecutar el script Python
            self.status_label.config(text="Ejecutando procesamiento Python...", fg="orange")
            self.root.update()  # Actualizar la interfaz
            
            # Cambiar al directorio del script y ejecutarlo
            script_dir = os.path.dirname(self.python_script)
            script_name = os.path.basename(self.python_script)
            
            # Ejecutar el script Python
            result = subprocess.run(
                ["python", script_name], 
                cwd=script_dir,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.status_label.config(
                    text="✅ Procesamiento Python completado!\nAhora puede ejecutar la validación BAT", 
                    fg="darkgreen"
                )
                self.btn_execute_bat.config(state="normal")
            else:
                messagebox.showerror("Error", f"Error en el script Python:\n{result.stderr}")
                self.status_label.config(text="Error en el script Python", fg="red")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al ejecutar script Python: {str(e)}")
            self.status_label.config(text="Error al ejecutar script Python", fg="red")
    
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
                messagebox.showinfo("Éxito", "Validación CAMIN ejecutada correctamente!")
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