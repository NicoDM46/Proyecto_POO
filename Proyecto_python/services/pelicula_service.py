from services.db import get_connection

def agregar_pelicula_bd(titulo, duracion_min, genero, clasificacion, imagen):
    conexion = get_connection()
    cursor = conexion.cursor()
    sql = """
        INSERT INTO peliculas (titulo, duracion_min, genero, clasificacion, imagen)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (titulo, duracion_min, genero, clasificacion, imagen))
    conexion.commit()
    conexion.close()
