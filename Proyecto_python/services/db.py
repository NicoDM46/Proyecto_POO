import mysql.connector

def get_connection():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="4623",
        database="proyecto_python"
    )
    return conexion
