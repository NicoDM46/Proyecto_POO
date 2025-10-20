from services.db import get_connection

# Crear un nuevo cliente
def crear_cliente(nombre, email="", telefono=""):
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, email, telefono) VALUES (%s, %s, %s)",
        (nombre, email, telefono)
    )
    conexion.commit()
    cliente_id = cursor.lastrowid  # <-- devuelve el ID generado automáticamente
    conexion.close()
    return cliente_id

def obtener_cliente_por_nombre(nombre):
    conexion = get_connection()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM clientes WHERE nombre = %s", (nombre,))
    cliente = cursor.fetchone()
    conexion.close()
    return cliente

# Listar todos los clientes
def listar_clientes():
    conexion = get_connection()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    conexion.close()
    return clientes

# Actualizar datos de un cliente
def actualizar_cliente(cliente_id, nombre=None, email=None, telefono=None):
    conexion = get_connection()
    cursor = conexion.cursor()
    sql = "UPDATE clientes SET "
    campos = []
    valores = []

    if nombre:
        campos.append("nombre = %s")
        valores.append(nombre)
    if email:
        campos.append("email = %s")
        valores.append(email)
    if telefono:
        campos.append("telefono = %s")
        valores.append(telefono)

    if campos:
        sql += ", ".join(campos) + " WHERE id = %s"
        valores.append(cliente_id)
        cursor.execute(sql, valores)
        conexion.commit()

    conexion.close()

# Eliminar un cliente
def eliminar_cliente(cliente_id):
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = %s", (cliente_id,))
    conexion.commit()
    conexion.close()
