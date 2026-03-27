from db import get_db_connection


class MascotasService:

    @staticmethod
    def obtener_mascotas(filtros=None):
        """
        Obtiene mascotas disponibles con filtros opcionales.
        Soporta: especie, q (búsqueda semántica NUI), raza, etapa.
        """
        if filtros is None:
            filtros = {}

        conn = get_db_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        sql = """
            SELECT pet_id, nombre, especie, raza, genero,
                   edad_anios, tamanio, nivel_socializacion,
                   nivel_independencia, main_image_url, descripcion
            FROM Pets
            WHERE estatus = 'Disponible'
        """
        params = []

        if filtros.get("especie"):
            sql += " AND especie = %s"
            params.append(filtros["especie"])

        # Búsqueda semántica NUI (OBJ-01 / RNF-03): busca en nombre, raza y descripción
        if filtros.get("q"):
            sql += " AND (nombre LIKE %s OR raza LIKE %s OR descripcion LIKE %s)"
            t = f"%{filtros['q']}%"
            params.extend([t, t, t])

        if filtros.get("raza"):
            sql += " AND raza LIKE %s"
            params.append(f"%{filtros['raza']}%")

        etapa = filtros.get("etapa")
        if etapa == "Cachorro":
            sql += " AND edad_anios < 1"
        elif etapa == "Joven":
            sql += " AND edad_anios >= 1 AND edad_anios <= 3"
        elif etapa == "Adulto":
            sql += " AND edad_anios > 3 AND edad_anios <= 7"
        elif etapa == "Senior":
            sql += " AND edad_anios > 7"

        sql += " ORDER BY created_at DESC"

        try:
            cursor.execute(sql, tuple(params))
            return cursor.fetchall()
        except Exception as e:
            print(f"Error SQL en obtener_mascotas: {e}")
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def obtener_mascota_por_id(pet_id):
        """Obtiene datos completos de una mascota para la vista de detalle (CU-03)."""
        conn = get_db_connection()
        if not conn:
            return None
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """SELECT pet_id, nombre, especie, raza, genero, edad_anios, tamanio,
                          nivel_socializacion, nivel_independencia, main_image_url,
                          descripcion, estatus
                   FROM Pets WHERE pet_id = %s""",
                (pet_id,)
            )
            return cursor.fetchone()
        except Exception as e:
            print(f"Error en obtener_mascota_por_id: {e}")
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def publicar_mascota(nombre, especie, raza, genero, edad_anios,
                         tamanio, descripcion, main_image_url=""):
        """Da de alta una nueva mascota (CU-06) y registra log (IRQ-03)."""
        conn = get_db_connection()
        if not conn:
            return False, "No se pudo conectar"
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO Pets (nombre, especie, raza, genero, edad_anios, tamanio,
                                     descripcion, main_image_url, estatus, created_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'Disponible', NOW())""",
                (nombre, especie, raza, genero, edad_anios, tamanio, descripcion, main_image_url)
            )
            nuevo_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO Logs (tipo_evento, descripcion, fecha_hora) VALUES (%s, %s, NOW())",
                ("Alta", f"Nueva mascota: {nombre} (ID: {nuevo_id})")
            )
            conn.commit()
            return True, f"'{nombre}' publicada con éxito"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def eliminar_mascota(pet_id):
        """Da de baja una mascota (CU-07) y registra log."""
        conn = get_db_connection()
        if not conn:
            return False, "Sin conexión"
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM Pets WHERE pet_id = %s", (pet_id,))
            cursor.execute(
                "INSERT INTO Logs (tipo_evento, descripcion, fecha_hora) VALUES (%s, %s, NOW())",
                ("Baja", f"Mascota ID {pet_id} eliminada")
            )
            conn.commit()
            return True, "Mascota eliminada"
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def obtener_todas_mascotas_admin():
        """Obtiene TODAS las mascotas para el panel admin (CU-07)."""
        conn = get_db_connection()
        if not conn:
            return []
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """SELECT pet_id, nombre, especie, raza, edad_anios, estatus, main_image_url
                   FROM Pets ORDER BY created_at DESC"""
            )
            return cursor.fetchall()
        except Exception as e:
            print(f"Error en obtener_todas_mascotas_admin: {e}")
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
