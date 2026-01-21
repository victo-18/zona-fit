from cliente_fit_db import Cliente
from zona_fit_db import ConectarDB


# Definicioon de la clase cliente DAO
class ClienteDao:
    SELECCIONAR = "SELECT * FROM cliente ORDER BY id"
    INSERTAR = 'INSERT INTO cliente(nombre,apellido,edad,membresia) VALUES(%s,%s,%s,%s)'
    ACTUALIZAR = 'UDATE cliente SET nombre=%s,apellido=%s,edad=%s,membresia=%s WHERE id=%s'
    ELIMINAR = 'DELETE FROM cliente WHERE id=%s'

    # Metodos de la clase
    @classmethod
    def seleccionar(cls):
        conexion = None
        try:
            conexion = ConectarDB.obtenerConexion()#Crear la conexion
            cursor = conexion.cursor() # Creamos el cursor
            cursor.execute(cls.SELECCIONAR)# Ejecutamos la consulta
            registros = cursor.fetchall()#Obtenemos los datos
            clientes = []
            for registros in registros:#Iteramos los datos
                #Reconstruimos el objecto clienta
                cliente = Cliente(registros[0], registros[1], registros[2], registros[3],registros[4])
                clientes.append(cliente)# Agregamos los datos a la lista
            return clientes
        except Exception as e:
            print(f"Error al seleccionar cliente: {e}")
        finally:
            if conexion is not None:
                cursor.close()
                ConectarDB.liberarConexion(conexion)
    #Metodo para insertar un nuevo usuario
    def isertarUsuario(self):
        pass

# Bloque de prueba
if __name__ == "__main__":
    cliente = ClienteDao()
    clientes = cliente.seleccionar()
    for ciente in clientes:
        print(ciente)
