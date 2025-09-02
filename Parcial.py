# Sistema para registrar viajes de transporte público en El Salvador
def main():
	viajes = []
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
			viajes.append({
				'ruta': ruta,
				'tipo': tipo,
				'tiempo': tiempo,
				'costo': costo
			})
			print("Viaje registrado correctamente.")
		elif opcion == '2':
			if not viajes:
				print("\nNo hay viajes registrados aún.")
			else:
				print("\n--- VIAJES GUARDADOS ---")
				print(f"{'#':<3} {'Ruta':<10} {'Tipo':<10} {'Tiempo (min)':<15} {'Costo ($)':<10}")
				print("-"*50)
				for i, v in enumerate(viajes, 1):
					print(f"{i:<3} {v['ruta']:<10} {v['tipo']:<10} {v['tiempo']:<15.2f} {v['costo']:<10.2f}")
		elif opcion == '3':
			break
		else:
			print("Opción no válida. Intente de nuevo.")

	# Mostrar viajes ordenados por orden de ingreso al salir
	print("\n--- VIAJES REGISTRADOS ---")
	if viajes:
		print(f"{'#':<3} {'Ruta':<10} {'Tipo':<10} {'Tiempo (min)':<15} {'Costo ($)':<10}")
		print("-"*50)
		for i, v in enumerate(viajes, 1):
			print(f"{i:<3} {v['ruta']:<10} {v['tipo']:<10} {v['tiempo']:<15.2f} {v['costo']:<10.2f}")
	else:
		print("No hay viajes registrados.")

	# Resumen semanal
	total_tiempo = sum(v['tiempo'] for v in viajes)
	total_costo = sum(v['costo'] for v in viajes)
	print("\n--- RESUMEN SEMANAL ---")
	print(f"Total gastado en transporte: ${total_costo:.2f}")
	print(f"Tiempo total invertido: {total_tiempo:.2f} minutos")

if __name__ == "__main__":
	main()
