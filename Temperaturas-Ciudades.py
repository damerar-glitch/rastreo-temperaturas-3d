# Proyecto: Rastreo de Temperaturas con Matriz 3D
# Autor: [DIEGO MERA]
# Descripción: Sistema para rastrear temperaturas diarias en ciudades del Ecuador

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

    # Calcular y mostrar promedios generales por ciudad (nueva funcionalidad)
    print("\n" + "=" * 50)
    promedios_generales = calcular_promedio_ciudad(temperaturas, ciudades)
    mostrar_promedios_generales(promedios_generales, ciudades)


def crear_matriz_temperaturas(ciudades, semanas=4, dias_semana=7):
    """
    Crea una matriz 3D para almacenar temperaturas.

    Args:
        ciudades (list): Lista de nombres de ciudades
        semanas (int): Número de semanas a registrar
        dias_semana (int): Número de días por semana

    Returns:
        list: Matriz 3D con estructura [ciudad][semana][día]
    """
    return [[[None for _ in range(dias_semana)] for _ in range(semanas)] for _ in range(len(ciudades))]


def generar_temperaturas_automatico(matriz, ciudades):
    """
    Genera temperaturas automáticamente basadas en rangos realistas para cada ciudad.

    Args:
        matriz (list): Matriz 3D donde se almacenarán las temperaturas
        ciudades (list): Lista de nombres de ciudades

    Returns:
        list: Matriz 3D con temperaturas generadas
    """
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
    """
    Muestra todas las temperaturas registradas en formato de tabla.

    Args:
        matriz (list): Matriz 3D con los datos de temperaturas
        ciudades (list): Lista de nombres de ciudades
    """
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
    """
    Calcula y muestra los promedios, mínimos y máximos semanales por ciudad.

    Args:
        matriz (list): Matriz 3D con los datos de temperaturas
        ciudades (list): Lista de nombres de ciudades
    """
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


def calcular_promedio_ciudad(matriz, ciudades):
    """
    Calcula la temperatura promedio general para cada ciudad durante todo el período.

    Args:
        matriz (list): Matriz 3D con estructura [ciudad][semana][día]
        ciudades (list): Lista de nombres de ciudades

    Returns:
        list: Lista de promedios generales para cada ciudad
    """
    promedios = []

    for i, ciudad in enumerate(ciudades):
        # Recopilar todas las temperaturas de la ciudad
        todas_temperaturas = []
        for semana in matriz[i]:
            for temperatura in semana:
                if temperatura is not None:
                    todas_temperaturas.append(temperatura)

        # Calcular promedio si hay datos
        if todas_temperaturas:
            promedio_ciudad = sum(todas_temperaturas) / len(todas_temperaturas)
            promedios.append(round(promedio_ciudad, 1))
        else:
            promedios.append(None)

    return promedios


def mostrar_promedios_generales(promedios, ciudades):
    """
    Muestra los promedios generales de temperatura por ciudad.

    Args:
        promedios (list): Lista de promedios calculados
        ciudades (list): Lista de nombres de ciudades
    """
    print("\n=== PROMEDIOS GENERALES POR CIUDAD ===")
    print("Ciudad      | Temperatura Promedio")
    print("-" * 35)

    for i, ciudad in enumerate(ciudades):
        if promedios[i] is not None:
            print(f"{ciudad:11} | {promedios[i]:8.1f}°C")
        else:
            print(f"{ciudad:11} | {'No data':>8}")


if __name__ == "__main__":
    main()