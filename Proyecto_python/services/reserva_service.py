from services.db import get_connection
from datetime import datetime

def crear_reserva(cliente_id, sala_id, pelicula_id, asiento, fecha_hora):
    conexion = get_connection()
    cursor = conexion.cursor()
    sql = """
    INSERT INTO reservas (cliente_id, sala_id, pelicula_id, asiento, fecha_hora, confirmada)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    valores = (cliente_id, sala_id, pelicula_id, asiento, fecha_hora, True)
    cursor.execute(sql, valores)
    conexion.commit()
    conexion.close()

def obtener_reservas():
    conexion = get_connection()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("""
        SELECT r.id, r.asiento, r.fecha_hora, 
               c.nombre AS cliente_nombre, c.email AS cliente_email, c.telefono AS cliente_telefono,
               s.tipo AS sala_tipo,
               p.titulo AS pelicula_titulo
        FROM reservas r
        JOIN clientes c ON r.cliente_id = c.id
        JOIN salas s ON r.sala_id = s.id
        JOIN peliculas p ON r.pelicula_id = p.id
        ORDER BY r.fecha_hora
    """)
    reservas = cursor.fetchall()
    cursor.close()
    conexion.close()
    return reservas

def obtener_asientos_ocupados(pelicula_id, sala_id, fecha_hora):
    conexion = get_connection()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("""
        SELECT asiento
        FROM reservas
        WHERE pelicula_id = %s AND sala_id = %s AND fecha_hora = %s AND confirmada = TRUE
    """, (pelicula_id, sala_id, fecha_hora))
    resultados = cursor.fetchall()
    cursor.close()
    conexion.close()
    return [r['asiento'] for r in resultados]
