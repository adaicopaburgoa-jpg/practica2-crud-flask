import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '',
    'database': 'academico',
    'charset': 'utf8mb4',
    'use_pure': True
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def obtener_carreras():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT c.id, c.nombre, c.descripcion, COUNT(e.id) AS total_estudiantes
            FROM carreras c
            LEFT JOIN estudiantes e ON c.id = e.carrera_id
            GROUP BY c.id, c.nombre, c.descripcion
            ORDER BY c.nombre ASC
        """
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

def obtener_carrera_por_id(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT id, nombre, descripcion FROM carreras WHERE id = %s"
        cursor.execute(query, (carrera_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

def existe_nombre_carrera(nombre, excluir_id=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if excluir_id:
            query = "SELECT COUNT(*) FROM carreras WHERE LOWER(nombre) = LOWER(%s) AND id != %s"
            cursor.execute(query, (nombre, excluir_id))
        else:
            query = "SELECT COUNT(*) FROM carreras WHERE LOWER(nombre) = LOWER(%s)"
            cursor.execute(query, (nombre,))
        return cursor.fetchone()[0] > 0
    finally:
        cursor.close()
        conn.close()

def insertar_carrera(nombre, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)"
        cursor.execute(query, (nombre, descripcion))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def actualizar_carrera(carrera_id, nombre, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s"
        cursor.execute(query, (nombre, descripcion, carrera_id))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def contar_estudiantes_por_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "SELECT COUNT(*) FROM estudiantes WHERE carrera_id = %s"
        cursor.execute(query, (carrera_id,))
        return cursor.fetchone()[0]
    finally:
        cursor.close()
        conn.close()

def borrar_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "DELETE FROM carreras WHERE id = %s"
        cursor.execute(query, (carrera_id,))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def obtener_estudiantes_de_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT id, nombre, apellido, correo 
            FROM estudiantes 
            WHERE carrera_id = %s 
            ORDER BY apellido ASC, nombre ASC
        """
        cursor.execute(query, (carrera_id,))
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

def obtener_estudiantes_paginados(busqueda='', carrera_id=None, pagina=1, por_pagina=5):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        condiciones = []
        parametros = []

        if busqueda:
            condiciones.append("(e.apellido LIKE %s OR e.correo LIKE %s)")
            like_val = f"%{busqueda}%"
            parametros.extend([like_val, like_val])

        if carrera_id:
            condiciones.append("e.carrera_id = %s")
            parametros.append(carrera_id)

        where_clause = "WHERE " + " AND ".join(condiciones) if condiciones else ""

        count_query = f"SELECT COUNT(*) AS total FROM estudiantes e {where_clause}"
        cursor.execute(count_query, tuple(parametros))
        total_registros = cursor.fetchone()['total']

        offset = (pagina - 1) * por_pagina
        data_query = f"""
            SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, c.nombre AS carrera_nombre
            FROM estudiantes e
            INNER JOIN carreras c ON e.carrera_id = c.id
            {where_clause}
            ORDER BY e.id DESC
            LIMIT %s OFFSET %s
        """
        cursor.execute(data_query, tuple(parametros + [por_pagina, offset]))
        estudiantes = cursor.fetchall()

        return estudiantes, total_registros
    finally:
        cursor.close()
        conn.close()

def obtener_estudiante_por_id(estudiante_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT id, nombre, apellido, correo, carrera_id FROM estudiantes WHERE id = %s"
        cursor.execute(query, (estudiante_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

def existe_correo_estudiante(correo, excluir_id=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if excluir_id:
            query = "SELECT COUNT(*) FROM estudiantes WHERE LOWER(correo) = LOWER(%s) AND id != %s"
            cursor.execute(query, (correo, excluir_id))
        else:
            query = "SELECT COUNT(*) FROM estudiantes WHERE LOWER(correo) = LOWER(%s)"
            cursor.execute(query, (correo,))
        return cursor.fetchone()[0] > 0
    finally:
        cursor.close()
        conn.close()

def insertar_estudiante(nombre, apellido, correo, carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (nombre, apellido, correo, carrera_id))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def actualizar_estudiante(estudiante_id, nombre, apellido, correo, carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = """
            UPDATE estudiantes 
            SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s 
            WHERE id = %s
        """
        cursor.execute(query, (nombre, apellido, correo, carrera_id, estudiante_id))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def borrar_estudiante(estudiante_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "DELETE FROM estudiantes WHERE id = %s"
        cursor.execute(query, (estudiante_id,))
        conn.commit()
    except Error as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()