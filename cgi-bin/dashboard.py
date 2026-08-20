#!python
import os
import sqlite3
import sys 

sys.stdout.reconfigure(encoding='utf-8')

#CABECERA HTTP
print("Content-Type: text/html; charset=utf-8\n\n")

#1.SEGURIDAD: VERIFICAR EL GAFETE (COOKIE)
#Si alguien intenta entrar directo a /cgi-bin/dashboard.py sin haberse logueado, lo sacamos
cookies = os.environ.get('HTTP_COOKIE', '')
if 'admin_uami=true' not in cookies:
    print("<script>window.location.href='/vistas/login.html';</script>")
    exit()

#nuevo candado de seguridad 
es_admin_principal = 'es_principal=true' in cookies

# 2.conexion A LA BASE DE DATOS
db_path = '../intranet.db'
if not os.path.exists(db_path):
    db_path = 'intranet.db'

conexion = sqlite3.connect(db_path)
cursor = conexion.cursor()

#Extraemos a todos los administradores
cursor.execute("SELECT id, username, es_principal FROM administradores")
lista_admins = cursor.fetchall()

# --- NUEVAS CONSULTAS PARA AVISOS  ---
# Sacamos los avisos activos
cursor.execute("SELECT id, titulo, fecha_creacion FROM avisos_activos ORDER BY id DESC")
lista_avisos = cursor.fetchall()
        
# Sacamos las últimas 10 acciones del historial
cursor.execute("SELECT admin_username, accion, fecha FROM auditoria_avisos ORDER BY id DESC LIMIT 10")
lista_auditoria = cursor.fetchall()

# AHORA SÍ CERRAMOS LA CONEXIÓN
conexion.close()

# 3. construccion DEL PANEL EN HTML
html = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Panel de Administración - Intranet UAMI</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;700&display=swap" rel="stylesheet">
    <style>
        body { background-color: #0d1f18; color: #f0fdf4; font-family: 'Outfit', sans-serif; margin: 0; padding: 40px; }
        .panel-container { max-width: 1000px; margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; gap: 30px; }
        .card { background: rgba(45, 106, 79, 0.1); border: 1px solid rgba(82, 183, 136, 0.2); border-radius: 20px; padding: 30px; }
        h1, h2 { color: #52b788; }
        table { width: 100%; border-collapse: collapse; margin-top: 15px; }
        th, td { text-align: left; padding: 10px; border-bottom: 1px solid rgba(82, 183, 136, 0.2); }
        .btn { padding: 8px 15px; background: #2d6a4f; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .btn-danger { background: #e63946; }
        input, textarea { width: 100%; padding: 10px; margin-top: 5px; margin-bottom: 15px; background: rgba(0,0,0,0.3); border: 1px solid #52b788; color: white; border-radius: 5px; }
    </style>
</head>
<body>

    <div style="display: flex; justify-content: space-between; align-items: center; max-width: 1000px; margin: 0 auto 30px;">
        <h1>🛡️ Centro de Mando UAMI</h1>
        <div style="display: flex; gap: 15px;">
            <a href="/index.html" class="btn">Ver Sitio Público</a>
            <button onclick="cerrarSesionPanel()" class="btn btn-danger">🚪 Salir</button>
        </div>
    </div>
    
    

    <div class="panel-container">
"""

#aqui inicia el primer bloqueo : gestion de administradores
if es_admin_principal:
    html += """
        <div class="card">
            <h2>👥 Administradores</h2>
            <table>
                <tr><th>ID</th><th>Usuario</th><th>Acción</th></tr>
"""

#dibujamos la tabla dinamicamente con los datos de Python
    for admin in lista_admins:
        admin_id, username, es_principal_db = admin
        html += f"<tr><td>{admin_id}</td><td>{username}</td><td>"
    
        #La regla de negocio: El principal no se borra
        if es_principal_db:
            html += "<span style='color: #95d5b2;'>Principal (Intocable)</span>"
        else:
            #formulario oculto que manda el id del usuario a eliminar
            html += f"""
            <form action="eliminar_admin.py" method="POST" style="display:inline;" onsubmit="return confirm('¿Seguro que deseas eliminar al usuario {username}?');">
                <input type="hidden" name="admin_id" value="{admin_id}">
                <button type="submit" class='btn btn-danger'>Eliminar</button>
            </form>
            """
        
        html += "</td></tr>"

    html += """
            </table>
            
            <h3 style="margin-top: 30px;">Agregar Nuevo</h3>
            <form action="procesar_admin.py" method="POST" id="form-nuevo-admin">
                <label>Usuario:</label>
                <input type="text" name="nuevo_user" required>
                
                <label>Contraseña:</label>
                <input type="password" name="nuevo_pass" id="pass1" required>

                <label>Confirmar Contraseña:</label>
                <input type="password" name="nuevo_pass_conf" id="pass2" required>
                
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 20px;">
                    <input type="checkbox" id="chk-mostrar" style="width: auto; margin: 0;">
                    <label for="chk-mostrar" style="font-size: 0.9em; color: #94a3b8; cursor: pointer;">👁️ Mostrar contraseñas</label>
                </div>
                
                <button type="submit" class="btn">Guardar Administrador</button>
            </form>
            
        </div>
    """
#Aqui finaliza el bloqueo , las demas tarjetas si se veran 
html += """
        
        <div class="card" style="display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; border: 2px dashed #52b788; background: rgba(82, 183, 136, 0.05);">
            <h2 style="color: #94a3b8;">🗣️ Módulo del Foro</h2>
            <p style="color: #f0fdf4; margin-bottom: 20px;">
                <em>[Espacio reservado para integración]</em><br>
                Insertar aquí todo lo del foro.
            </p>
        </div>
        
        <div class="card">
            <h2>📢 Publicar Nuevo Aviso</h2>
            <form action="procesar_aviso.py" method="POST" enctype="multipart/form-data">
                <label>Título (Máx 30 letras):</label>
                <input type="text" name="titulo" maxlength="30" required>
                
                <label>Resumen (Texto corto para la ventana - Máx 40 palabras):</label>
                <textarea name="texto_corto" rows="2" maxlength="200" required></textarea>

                <label>Detalle Completo (Para cuando le den a 'Leer más'):</label>
                <textarea name="texto_completo" rows="4" required></textarea>
                
                <label>Enlace / Link (Opcional):</label>
                <input type="url" name="enlace_url" placeholder="https://www.uam.mx">

                <label>Adjuntar Imagen (Opcional, Máx 2MB):</label>
                <input type="file" name="imagen" accept="image/png, image/jpeg, image/jpg">
                
                <button type="submit" class="btn" style="margin-top: 15px; width: 100%;">Publicar Aviso</button>
            </form>
        </div>
        <div class="card" style="margin-top: 30px;">
            <h2>🛠️ Gestionar Avisos Expuestos</h2>
            <table style="width: 100%; text-align: left; border-collapse: collapse;">
                <tr style="border-bottom: 2px solid #52b788;">
                    <th>ID</th>
                    <th>Título</th>
                    <th>Fecha de Publicación</th>
                    <th>Acción</th>
                </tr>
"""
# CICLO FOR DE AVISOS 
for aviso in lista_avisos:
    aviso_id = aviso[0]
    titulo = aviso[1]
    fecha = aviso[2]
    
    html += f"""
                <tr style="border-bottom: 1px solid rgba(82, 183, 136, 0.3);">
                    <td style="padding: 10px 0;">{aviso_id}</td>
                    <td>{titulo}</td>
                    <td>{fecha}</td>
                    <td>
                        <form action="eliminar_aviso.py" method="POST" style="display:inline;" onsubmit="return confirm('¿Seguro que deseas eliminar el aviso: {titulo}?');">
                            <input type="hidden" name="aviso_id" value="{aviso_id}">
                            <button type="submit" class='btn btn-danger' style="padding: 5px 10px; font-size: 0.8em;">🗑️ Eliminar</button>
                        </form>
                    </td>
                </tr>
    """

html += """
            </table>
        </div>
"""

#segundo bloqueo : historial de auditoria

if es_admin_principal:
    html += """
        <div class="card" style="margin-top: 30px; background: rgba(0,0,0,0.2); border: 1px solid #2d6a4f;">
            <h2 style="color: #94a3b8; font-size: 1.2em;">🕵️ Historial de Actividad (Últimos 10 movimientos)</h2>
            <ul style="list-style: none; padding: 0; margin: 0; color: #cbd5e1; font-size: 0.9em;">
    """
        
    # LÓGICA DEL HISTORIAL
    if not lista_auditoria:
        html += "<li>No hay movimientos recientes.</li>"
    else:
        for accion in lista_auditoria:
            html += f"<li style='margin-bottom: 5px;'>⏳ <strong>{accion[2]}</strong> | 👤 <em>{accion[0]}</em> {accion[1]}</li>"
        
    html += """
            </ul>
        </div>
    """
# fin del segundo bloqueo
#cerramos pagina y agregamos el script protegido
html += """
    </div>
    
    <script>
        //logica de cerrar sesion desde el panel
        function cerrarSesionPanel() {
            const seguro = confirm("¿Estas seguro de que deseas cerrar sesion?");
            if (seguro) {
                //destruimos la cookie general
                document.cookie = "admin_uami=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
                // destruimos la cookie de administrador principal por seguridad
                document.cookie = "es_principal=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
                //lo aventamos al index
                window.location.href = "/index.html";
            }
        }
        
        //logica de mostrar/ocultar
        const chkMostrar = document.getElementById('chk-mostrar');
        const pass1 = document.getElementById('pass1');
        const pass2 = document.getElementById('pass2');
        
        //agregamos las reglas si el formulario existe en la pantalla
        if (chkMostrar && pass1 && pass2){
            chkMostrar.addEventListener('change', function() {
                const tipo = this.checked ? 'text' : 'password';
                pass1.type = tipo;
                pass2.type = tipo;
            });

            //logica de confirmacion antes de enviar
            const formAdmin = document.getElementById('form-nuevo-admin');
            if (forAdmin) {
                formAdmin.addEventListener('submit', function(e) {
                    if (pass1.value !== pass2.value) {
                        e.preventDefault(); // Detiene el envío a Python
                        alert('⚠️ Las contraseñas no coinciden. Por favor, revísalas.');
                    }
                });
            }
        }
    </script>
    
</body>
</html>
"""

print(html)