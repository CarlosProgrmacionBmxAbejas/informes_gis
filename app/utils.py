import json
import os
import shutil
from datetime import datetime

def load_config():
    """Cargar configuración desde el archivo JSON"""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'config.json')
    with open(config_path, 'r') as f:
        return json.load(f)

def get_download_filename(original_path):
    """Generar nombre de archivo para descarga con timestamp"""
    original_name = os.path.basename(original_path)
    name_without_ext = os.path.splitext(original_name)[0]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{name_without_ext}_transformado_{timestamp}.xlsx"