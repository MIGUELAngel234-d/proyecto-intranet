import sqlite3

print("🛠️ Actualizando base de datos para el módulo de avisos...")

# Conectamos a la base de datos existente
conexion = sqlite3.connect('intranet.db')
cursor = conexion.cursor()

# 1. Creamos la tabla para los avisos
cursor.execute('''
    CREATE TABLE IF NOT EXISTS avisos_activos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        texto_corto TEXT NOT NULL,
        texto_completo TEXT NOT NULL,
        imagen_ruta TEXT,
        enlace_url TEXT,
        fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# 2. Creamos la tabla para el historial/auditoría
cursor.execute('''
    CREATE TABLE IF NOT EXISTS auditoria_avisos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        admin_username TEXT NOT NULL,
        accion TEXT NOT NULL,
        fecha DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

conexion.commit()
conexion.close()
print("✅ ¡Tablas creadas con éxito! La base de datos está lista y el trabajo del equipo está intacto.")