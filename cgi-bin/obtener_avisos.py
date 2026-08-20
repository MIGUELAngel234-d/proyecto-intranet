#!python
import os
import sys
import sqlite3
import json

# Forzamos UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# Le decimos al navegador que le vamos a mandar datos puros (JSON), no HTML
print("Content-Type: application/json; charset=utf-8\n\n")

directorio_actual = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.abspath(os.path.join(directorio_actual, '..', 'intranet.db'))

avisos_activos = []

if os.path.exists(db_path):
    conexion = sqlite3.connect(db_path)
    # Esta línea mágica hace que SQLite nos devuelva diccionarios en lugar de tuplas
    conexion.row_factory = sqlite3.Row 
    cursor = conexion.cursor()
    
    # EL BORRADO PEREZOSO: Solo traemos los que tengan menos de 14 días de antigüedad
    cursor.execute("""
        SELECT id, titulo, texto_corto, texto_completo, imagen_ruta, enlace_url 
        FROM avisos_activos 
        WHERE fecha_creacion >= datetime('now', '-14 days')
        ORDER BY id ASC
    """)
    
    # Convertimos cada fila en un diccionario y lo metemos a la lista
    for fila in cursor.fetchall():
        avisos_activos.append(dict(fila))
        
    conexion.close()

# Imprimimos la lista convertida en formato JSON
print(json.dumps(avisos_activos, ensure_ascii=False))