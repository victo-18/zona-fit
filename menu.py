from cliente_dao import ClienteDao
from cliente_fit_db import Cliente


class MenuApp:

    def __init__(self):
        self._cliente = ClienteDao()

    def iniciar(self):
        print("****----WELCOME TO ZONA FIT----****")
        try:
            opcion = None

            while (opcion != 5):
                self.mostrarMenu()
                opcion = int(input("Ingrese su opcion para continuar: "))
                if opcion == 1:
                    self.mostrarCliente()
                elif opcion == 2:
                    self.crearCliente()
                elif opcion == 3:
                    self.editarCliente()
                elif opcion == 4:
                    self.eliminarCliente()
                elif opcion == 5:
                    print("Gracias por utilizar nuestro servicio")
                    return
                else:
                    print("Opcion no valida")
        except Exception as e:
            print(f"Error al iniciar: {e}")

    def mostrarMenu(self):
        print(
            '''
            Menú principal:\n
            1. Selecionar cliente\n
            2. Insertar cliente\n
            3. Editar cliente\n
            4. Eliminar cliente\n
            5. Salir
            '''
        )

    def mostrarCliente(self):
        clientes = self._cliente.seleccionar()
        for cliente in clientes:
            print(cliente)

    def crearCliente(self):
        try:

            while True:
                nombre = input("Ingrese su nombre: ")
                apellido = input("Ingrese su apellido: ")
                edad = input("Ingrese su edad: ")
                membresia = input("Ingrese su membresia: ")
                if not (nombre and nombre and apellido and edad.isdigit() and membresia.isdigit()):
                    print("Ingrese un valor valido")
                elif int(edad) < 18:
                    print("Eres menor de edad, no se admiten menores")
                elif int(edad) >= 90:
                    print("La edad maxima para registrarse es 89 años")
                else:
                    cliente = Cliente(nombre, apellido, int(edad), int(membresia))
                    cliente = self._cliente.isertarUsuario(cliente)
                    print(cliente)
                    return
        except Exception as e:
            print(f"Error al crear cliente: {e}")

    def editarCliente(self):
        try:

            while True:
                id = input("Ingrese su id del cliente: ")
                nombre = input("Ingrese su nombre: ")
                apellido = input("Ingrese su apellido: ")
                edad = input("Ingrese su edad: ")
                membresia = input("Ingrese su membresia: ")
                if not (nombre and apellido and edad.isdigit() and membresia.isdigit() and id.isdigit()):
                    print("Ingrese un valor valido")
                else:
                    cliente = Cliente(int(id), nombre, apellido, int(edad), int(membresia))
                    respuesta = self._cliente.actualizarCliente(cliente)
                    print(respuesta)
                    return

        except Exception as e:
            print(f"Error al crear cliente: {e}")

    def eliminarCliente(self):
        try:

            while True:
                id_eliminar = input("Ingrese su id del cliente: ").strip()
                if not id_eliminar.isdigit():
                    print("Ingrese un valor valido")
                else:
                    respuesta = self._cliente.eliminarCliente(int(id_eliminar))
                    print(respuesta)
                    return
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")


# Bloque de ejecucion
if __name__ == "__main__":
    menu = MenuApp()
    menu.iniciar()
