# /AUTOMATIZACION_BOCETOS/ejecutor_bat.py
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import subprocess
import shutil
from datetime import datetime

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Procesamiento de Archivos")
        self.root.geometry("600x400")
        
        self.create_lobby()
    
    def create_lobby(self):
        # Título principal
        title_label = tk.Label(
            self.root, 
            text="Sistema de Procesamiento de Archivos",
            font=("Arial", 16, "bold"),
            fg="darkblue"
        )
        title_label.pack(pady=20)
        
        # Subtítulo
        subtitle_label = tk.Label(
            self.root, 
            text="Seleccione una opción:",
            font=("Arial", 12),
            fg="gray"
        )
        subtitle_label.pack(pady=5)
        
        # Marco para los botones
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=30)
        
        # Botón 1: Procesador XLSX (tu aplicación actual)
        self.btn_xlsx = tk.Button(
            button_frame, 
            text="Procesador de Archivos XLSX", 
            command=self.open_xlsx_processor,
            bg="lightblue",
            font=("Arial", 12),
            height=2,
            width=25
        )
        self.btn_xlsx.grid(row=0, column=0, padx=10, pady=10)
        
        # Botón 2: (Puedes agregar funcionalidad posteriormente)
        self.btn_option2 = tk.Button(
            button_frame, 
            text="Opción 2 (Próximamente)", 
            command=self.option2,
            bg="lightgreen",
            font=("Arial", 12),
            height=2,
            width=25,
            state="normal"
        )
        self.btn_option2.grid(row=0, column=1, padx=10, pady=10)
        
        # Botón 3: (Puedes agregar funcionalidad posteriormente)
        self.btn_option3 = tk.Button(
            button_frame, 
            text="Opción 3 (Próximamente)", 
            command=self.option3,
            bg="orange",
            font=("Arial", 12),
            height=2,
            width=25,
            state="normal"
        )
        self.btn_option3.grid(row=1, column=0, padx=10, pady=10)
        
        # Botón 4: (Puedes agregar funcionalidad posteriormente)
        self.btn_option4 = tk.Button(
            button_frame, 
            text="Opción 4 (Próximamente)", 
            command=self.option4,
            bg="lightcoral",
            font=("Arial", 12),
            height=2,
            width=25,
            state="normal"
        )
        self.btn_option4.grid(row=1, column=1, padx=10, pady=10)
        
        # Información de la aplicación
        info_text = """
        Sistema de procesamiento de archivos desarrollado para 
        la validación y transformación de documentos XLSX.
        """
        info_label = tk.Label(
            self.root, 
            text=info_text,
            font=("Arial", 10),
            fg="darkgray",
            justify="center"
        )
        info_label.pack(pady=20)
    
    def open_xlsx_processor(self):
        # Ocultar la ventana principal
        self.root.withdraw()
        
        # Crear una nueva ventana para el procesador XLSX
        xlsx_window = tk.Toplevel(self.root)
        xlsx_app = XLSXProcessorApp(xlsx_window)
        
        # Configurar qué hacer cuando se cierre la ventana del procesador
        xlsx_window.protocol("WM_DELETE_WINDOW", lambda: self.on_xlsx_close(xlsx_window))
    
    def on_xlsx_close(self, window):
        # Cerrar la ventana del procesador y mostrar el lobby principal
        window.destroy()
        self.root.deiconify()
    
    def option2(self):
        messagebox.showinfo("Opción 2", "Esta funcionalidad estará disponible próximamente.")
    
    def option3(self):
        messagebox.showinfo("Opción 3", "Esta funcionalidad estará disponible próximamente.")
    
    def option4(self):
        messagebox.showinfo("Opción 4", "Esta funcionalidad estará disponible próximamente.")


class XLSXProcessorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Procesador de Archivos XLSX")
        self.root.geometry("600x250")
        
        # Configura tus rutas aquí
        self.bat_path = r"C:\Users\exsscacacere\Documents\soporte_gis\scripts_python\PythonGEObat\Validacion_CAMDIR.bat"
        self.destination_path = r"C:\Users\exsscacacere\Documents\archivo_procesado.xlsx"
        self.processed_file = None
        
        self.create_widgets()
    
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
            original_name = os.path.basename(self.original_path)
            name_without_ext = os.path.splitext(original_name)[0]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            suggested_name = f"{name_without_ext}_transformado_{timestamp}.xlsx"
            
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

# Ejecutar la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()