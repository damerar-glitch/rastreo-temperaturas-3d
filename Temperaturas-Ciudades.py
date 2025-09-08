def main():
    # Definir ciudades principales del Ecuador
    ciudades = ["Quito", "Guayaquil", "Cuenca"]
    semanas = 4
    dias_semana = 7

    # Crear matriz 3D para temperaturas
    temperaturas = crear_matriz_temperaturas(ciudades, semanas, dias_semana)

    # Generar temperaturas automáticamente
    temperaturas = generar_temperaturas_automatico(temperaturas, ciudades)

    # Mostrar todas las temperaturas
    mostrar_temperaturas(temperaturas, ciudades)

    # Calcular y mostrar promedios semanales
    calcular_promedios_semanales(temperaturas, ciudades)


def crear_matriz_temperaturas(ciudades, semanas=4, dias_semana=7):
    return [[[None for _ in range(dias_semana)] for _ in range(semanas)] for _ in range(len(ciudades))]


def generar_temperaturas_automatico(matriz, ciudades):
    import random

    rangos_temperatura = {
        "Quito": (8, 22),
        "Guayaquil": (22, 32),
        "Cuenca": (10, 24)
    }

    for i, ciudad in enumerate(ciudades):
        temp_min, temp_max = rangos_temperatura[ciudad]
        for semana in range(len(matriz[i])):
            for dia in range(len(matriz[i][semana])):
                variacion_estacional = random.uniform(-2, 2) * (semana / 4)
                temperatura = random.uniform(temp_min, temp_max) + variacion_estacional
                matriz[i][semana][dia] = round(temperatura, 1)

    print("Temperaturas generadas exitosamente!")
    return matriz


def mostrar_temperaturas(matriz, ciudades):
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

    print("\n=== TEMPERATURAS REGISTRADAS ===")
    for i, ciudad in enumerate(ciudades):
        print(f"\n{ciudad}:")
        print("Semana | " + " | ".join(dias) + " |")
        print("-" * (9 + 7 * 6))

        for semana in range(len(matriz[i])):
            fila = [f"{semana + 1:2}"]
            for dia in range(len(matriz[i][semana])):
                temp = matriz[i][semana][dia]
                fila.append(f"{temp:5.1f}°C" if temp is not None else "  N/A")
            print(" | ".join(fila))


def calcular_promedios_semanales(matriz, ciudades):
    print("\n=== PROMEDIOS SEMANALES ===")

    for i, ciudad in enumerate(ciudades):
        print(f"\n{ciudad}:")
        print("Semana | Promedio | Mínimo | Máximo")
        print("-" * 35)

        for semana in range(len(matriz[i])):
            temps_semana = [temp for temp in matriz[i][semana] if temp is not None]
            if temps_semana:
                promedio = sum(temps_semana) / len(temps_semana)
                temp_min = min(temps_semana)
                temp_max = max(temps_semana)
                print(f"{semana + 1:6} | {promedio:8.1f}°C | {temp_min:6.1f}°C | {temp_max:6.1f}°C")


if __name__ == "__main__":
    main()