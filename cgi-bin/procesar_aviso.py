#!python
import os
import sys
import sqlite3
import uuid  # Para generar nombres de archivo únicos
import traceback
from email.parser import BytesParser
from email.policy import default

# Forzamos la salida estándar a UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# 1. SEGURIDAD: Verificamos el gafete
cookies = os.environ.get('HTTP_COOKIE', '')
if 'admin_uami=true' not in cookies:
    print("Content-Type: text/html; charset=utf-8\n\n<script>window.location.href='/vistas/login.html';</script>")
    exit()

try:
    # 2. LEER LA DATA MULTIPART (El truco del correo electrónico)
    content_length = int(os.environ.get('CONTENT_LENGTH', 0))
    raw_data = sys.stdin.buffer.read(content_length)
    content_type = os.environ.get('CONTENT_TYPE', '')
    
    # Formamos un mensaje falso pegando la cabecera con los datos crudos
    headers = f"Content-Type: {content_type}\r\n\r\n".encode('utf-8')
    full_msg = headers + raw_data
    
    # Usamos el parser de correos de Python para separar fotos de textos
    msg = BytesParser(policy=default).parsebytes(full_msg)

    # Variables para guardar lo que vayamos encontrando
    campos = {}
    imagen_ruta_db = ""

    # Revisamos cada "pedazo" de los datos
    for part in msg.iter_parts():
        form_data = part.get("Content-Disposition", "")
        if "name=" in form_data:
            # Extraemos cómo se llama el campo (ej: "titulo", "imagen")
            name = form_data.split('name="')[1].split('"')[0]
            
            # SI ES UN ARCHIVO (Imagen)
            if part.get_filename():
                filename = part.get_filename()
                file_data = part.get_payload(decode=True)
                
                if file_data and len(file_data) > 0:
                    # 1. Obtenemos la ruta real de donde está este script (tu_proyecto/cgi-bin)
                    directorio_actual = os.path.dirname(os.path.abspath(__file__))
                    # 2. Construimos la ruta exacta hacia recursos
                    carpeta_destino = os.path.join(directorio_actual, '..', 'recursos', 'imagenes', 'avisos')
                    # 3. Limpiamos la ruta matemáticamente
                    carpeta_destino = os.path.abspath(carpeta_destino)
                    
                    if not os.path.exists(carpeta_destino):
                        os.makedirs(carpeta_destino)
                        
                    # Truco: Le damos un nombre aleatorio (UUID) para que no se borren fotos si dos se llaman "foto1.jpg"
                    extension = filename.split('.')[-1]
                    nuevo_nombre = f"aviso_{uuid.uuid4().hex[:8]}.{extension}"
                    ruta_guardado = os.path.join(carpeta_destino, nuevo_nombre)
                    
                    # Guardamos la foto físicamente en la computadora
                    with open(ruta_guardado, 'wb') as f:
                        f.write(file_data)
                        
                    # Esta es la ruta limpia que guardaremos en SQLite para que el HTML la lea
                    imagen_ruta_db = f"recursos/imagenes/avisos/{nuevo_nombre}"
            
            # SI ES TEXTO NORMAL
            else:
                texto_sucio = part.get_payload(decode=True)
                if texto_sucio:
                    campos[name] = texto_sucio.decode('utf-8').strip()

    # 3. GUARDAR EN LA BASE DE DATOS
    if 'titulo' in campos and campos['titulo']:
        directorio_actual = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.abspath(os.path.join(directorio_actual, '..', 'intranet.db'))
            
        conexion = sqlite3.connect(db_path)
        cursor = conexion.cursor()
        
        # Guardamos el aviso
        cursor.execute("""
            INSERT INTO avisos_activos (titulo, texto_corto, texto_completo, imagen_ruta, enlace_url) 
            VALUES (?, ?, ?, ?, ?)
        """, (campos.get('titulo',''), campos.get('texto_corto',''), campos.get('texto_completo',''), imagen_ruta_db, campos.get('enlace_url','')))
        
        # Guardamos el registro en la bitácora de auditoría
        accion_log = f"Publicó el aviso: {campos.get('titulo','')}"
        cursor.execute("INSERT INTO auditoria_avisos (admin_username, accion) VALUES (?, ?)", ('Admin', accion_log))
        
        conexion.commit()
        conexion.close()

    # 4. REDIRECCIÓN EXITOSA
    print("Content-Type: text/html; charset=utf-8\n\n<script>window.location.href='/cgi-bin/dashboard.py';</script>")

except Exception as e:
    # SI ALGO FALLA, MOSTRAMOS LA PANTALLA ROJA CON EL ERROR
    print("Content-Type: text/html; charset=utf-8\n\n")
    print(f"<div style='background:#e63946; color:white; padding:20px;'><h1>Error Crítico:</h1><pre>{traceback.format_exc()}</pre><a href='/cgi-bin/dashboard.py' style='color:white;'>Volver</a></div>")