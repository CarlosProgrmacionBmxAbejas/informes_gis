import tkinter as tk
from tkinter import messagebox
from .xlsx_processor import XLSXProcessorApp
from .cam_indirecta_processor import CAMIndirectaProcessorApp  # Importar la nueva clase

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
            text="Validación Data Maestra CAM Directa", 
            command=self.open_xlsx_processor,
            bg="lightblue",
            font=("Arial", 12),
            height=2,
            width=30
        )
        self.btn_xlsx.grid(row=0, column=0, padx=10, pady=10)
        
        # Botón 2: (Para futuras funcionalidades)
        self.btn_option2 = tk.Button(
            button_frame, 
            text="Validación Data Maestra CAM Indirecta", 
            command=self.option2,
            bg="lightgreen",
            font=("Arial", 12),
            height=2,
            width=30,
            state="normal"
        )
        self.btn_option2.grid(row=0, column=1, padx=10, pady=10)
        
        # Botón 3: (Para futuras funcionalidades)
        self.btn_option3 = tk.Button(
            button_frame, 
            text="Informe Histórico Modificaciones", 
            command=self.option3,
            bg="orange",
            font=("Arial", 12),
            height=2,
            width=30,
            state="normal"
        )
        self.btn_option3.grid(row=1, column=0, padx=10, pady=10)
        
        # Botón 4: (Para futuras funcionalidades)
        self.btn_option4 = tk.Button(
            button_frame, 
            text="Informe Histórico Comercial", 
            command=self.option4,
            bg="lightcoral",
            font=("Arial", 12),
            height=2,
            width=30,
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
        xlsx_app = XLSXProcessorApp(xlsx_window, self.on_xlsx_close)
    
    def open_cam_indirecta_processor(self):
        # Ocultar la ventana principal
        self.root.withdraw()
        
        # Crear una nueva ventana para el procesador de indirecta
        indirecta_window = tk.Toplevel(self.root)
        indirecta_app = CAMIndirectaProcessorApp(indirecta_window, self.on_xlsx_close)
    
    def on_xlsx_close(self):
        # Mostrar el lobby principal cuando se cierra el procesador
        self.root.deiconify()
    
    def option2(self):
        # Cambiar esta función para que abra el procesador de indirecta
        self.open_cam_indirecta_processor()
    
    def option3(self):
        messagebox.showinfo("Opción 3", "Esta funcionalidad estará disponible próximamente.")
    
    def option4(self):
        messagebox.showinfo("Opción 4", "Esta funcionalidad estará disponible próximamente.")