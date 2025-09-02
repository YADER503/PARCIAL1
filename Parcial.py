"""
Sistema para registrar viajes de transporte público en El Salvador .
"""

# Clase que representa un viaje
class Viaje:
    def __init__(self, ruta, tipo, tiempo, costo):
        self.ruta = ruta
        self.tipo = tipo
        self.tiempo = tiempo
        self.costo = costo

    def mostrar(self, num):
        print(f"{num:<3} {self.ruta:<10} {self.tipo:<10} {self.tiempo:<15.2f} {self.costo:<10.2f}")

# Clase que gestiona el registro de viajes
class RegistroViajes:
    def __init__(self):
        self.viajes = []

    def agregar_viaje(self, viaje):
        self.viajes.append(viaje)

    def mostrar_viajes(self):
        if not self.viajes:
            print("No hay viajes registrados.")
        else:
            print(f"{'#':<3} {'Ruta':<10} {'Tipo':<10} {'Tiempo (min)':<15} {'Costo ($)':<10}")
            print("-"*50)
            for i, v in enumerate(self.viajes, 1):
                v.mostrar(i)

    def total_tiempo(self):
        return sum(v.tiempo for v in self.viajes)

    def total_costo(self):
        return sum(v.costo for v in self.viajes)

def main():
    registro = RegistroViajes()
    print("Registro de viajes de transporte público (El Salvador)")
    while True:
        print("\nMenú principal:")
        print("1. Registrar nuevo viaje")
        print("2. Ver viajes guardados")
        print("3. Salir y mostrar resumen semanal")
        opcion = input("Seleccione una opción (1-3): ")
        if opcion == '1':
            print("\nIngrese los datos del viaje:")
            ruta = input("Ruta (ejemplo: 42A, rural, etc.): ")
            tipo = input("Tipo de ruta (urbana/rural): ")
            try:
                tiempo = float(input("Tiempo invertido (minutos): "))
                costo = float(input("Costo del viaje ($): "))
            except ValueError:
                print("Por favor ingrese valores numéricos válidos para tiempo y costo.")
                continue
            viaje = Viaje(ruta, tipo, tiempo, costo)
            registro.agregar_viaje(viaje)
            print("Viaje registrado correctamente.")
        elif opcion == '2':
            print("\n--- VIAJES GUARDADOS ---")
            registro.mostrar_viajes()
        elif opcion == '3':
            break
        else:
            print("Opción no válida. Intente de nuevo.")

    print("\n--- VIAJES REGISTRADOS ---")
    registro.mostrar_viajes()
    print("\n--- RESUMEN SEMANAL ---")
    print(f"Total gastado en transporte: ${registro.total_costo():.2f}")
    print(f"Tiempo total invertido: {registro.total_tiempo():.2f} minutos")

if __name__ == "__main__":
    main()
