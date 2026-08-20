#!python
import os
import sys
import urllib.parse
import sqlite3

sys.stdout.reconfigure(encoding='utf-8')

# 1. Verificar gafete
cookies = os.environ.get('HTTP_COOKIE', '')
if 'admin_uami=true' not in cookies:
    print("Content-Type: text/html; charset=utf-8\n\n<script>window.location.href='/vistas/login.html';</script>")
    exit()

content_length = int(os.environ.get('CONTENT_LENGTH', 0))
post_data = sys.stdin.read(content_length)
form = urllib.parse.parse_qs(post_data)
aviso_id = form.get("aviso_id", [None])[0]

if aviso_id:
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.abspath(os.path.join(directorio_actual, '..', 'intranet.db'))
    
    conexion = sqlite3.connect(db_path)
    cursor = conexion.cursor()
    
    # Primero obtenemos la ruta de la imagen para borrarla físicamente
    cursor.execute("SELECT imagen_ruta FROM avisos_activos WHERE id = ?", (aviso_id,))
    resultado = cursor.fetchone()
    
    if resultado and resultado[0]:
        ruta_imagen_fisica = os.path.abspath(os.path.join(directorio_actual, '..', resultado[0]))
        if os.path.exists(ruta_imagen_fisica):
            try:
                os.remove(ruta_imagen_fisica) # Borramos el archivo .jpg/.png
            except:
                pass
                
    # Luego borramos el registro de la base de datos
    cursor.execute("DELETE FROM avisos_activos WHERE id = ?", (aviso_id,))
    
    # Registramos en la auditoría que alguien borró un aviso
    cursor.execute("INSERT INTO auditoria_avisos (admin_username, accion) VALUES (?, ?)", ('Admin', f'Eliminó el aviso ID: {aviso_id}'))
    
    conexion.commit()
    conexion.close()

# Regresamos al panel
print("Content-Type: text/html; charset=utf-8\n\n<script>window.location.href='/cgi-bin/dashboard.py';</script>")