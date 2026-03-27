import mysql.connector

def get_db_connection():
    try:
        # Configuración de la conexión
        connection = mysql.connector.connect(
            host="localhost",        # Déjalo así si pruebas en tu laptop
            user="root",             # Usuario por defecto de XAMPP/Workbench
            password="123456", # <--- ¡AQUÍ PON TU CONTRASEÑA DE MYSQL!
            database="adoptamx", # <--- ¡PON EL NOMBRE EXACTO DE TU BD!
            port=3306
        )
        return connection

    except mysql.connector.Error as err:
        print(f"❌ Error al conectar a la Base de Datos: {err}")
        return None

# --- Bloque de prueba ---
# Si ejecutas este archivo solo, te dirá si la conexión funciona
if __name__ == "__main__":
    conn = get_db_connection()
    if conn and conn.is_connected():
        print("✅ ¡Conexión exitosa a MySQL!")
        conn.close()
    else:
        print("⚠️ No se pudo conectar.")