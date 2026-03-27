from db import get_db_connection


class SolicitudesService:

    @staticmethod
    def crear_solicitud(nombre_completo, telefono, correo, pet_id):
        """
        Inserta una nueva solicitud de adopción (IRQ-02) y registra el log (IRQ-03).
        Retorna True si fue exitoso, False si hubo error.
        """
        conn = get_db_connection()
        if not conn:
            return False, "No se pudo conectar a la base de datos"

        cursor = conn.cursor(dictionary=True)
        try:
            # 1. Verificar que la mascota sigue disponible (Excepción E2 del CU-04)
            cursor.execute(
                "SELECT estatus FROM Pets WHERE pet_id = %s",
                (pet_id,)
            )
            mascota = cursor.fetchone()

            if not mascota:
                return False, "Mascota no encontrada"

            if mascota["estatus"] != "Disponible":
                return False, "Mascota ya no disponible"

            # 2. Insertar la solicitud (IRQ-02)
            sql_solicitud = """
                INSERT INTO Solicitudes (nombre_completo, telefono, correo, pet_id, fecha_solicitud)
                VALUES (%s, %s, %s, %s, NOW())
            """
            cursor.execute(sql_solicitud, (nombre_completo, telefono, correo, pet_id))

            # 3. Registrar Log automático (IRQ-03 / CU-08)
            sql_log = """
                INSERT INTO Logs (tipo_evento, descripcion, fecha_hora)
                VALUES (%s, %s, NOW())
            """
            desc_log = f"Solicitud de adopción recibida — Mascota ID: {pet_id} — Solicitante: {correo}"
            cursor.execute(sql_log, ("Solicitud", desc_log))

            conn.commit()
            return True, "Solicitud enviada con éxito"

        except Exception as e:
            print(f"Error en crear_solicitud: {e}")
            conn.rollback()
            return False, str(e)
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    @staticmethod
    def obtener_solicitudes_por_mascota(pet_id):
        """Obtiene todas las solicitudes de una mascota (para el panel admin)."""
        conn = get_db_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT s.*, p.nombre as nombre_mascota
                FROM Solicitudes s
                JOIN Pets p ON s.pet_id = p.pet_id
                WHERE s.pet_id = %s
                ORDER BY s.fecha_solicitud DESC
                """,
                (pet_id,)
            )
            return cursor.fetchall()
        except Exception as e:
            print(f"Error en obtener_solicitudes_por_mascota: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
