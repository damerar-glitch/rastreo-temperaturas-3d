def suma_matriz_2d():
    temperaturas_semana = [
        [22.5, 23.1, 24.3, 25.0, 24.8, 23.5, 22.0],
        [21.8, 22.4, 23.7, 24.5, 24.2, 22.9, 21.5],
        [20.5, 21.2, 22.8, 23.9, 23.5, 22.1, 20.8]
    ]

    print("=== SUMA CON BUCLE 2D ===")

    for semana, temps in enumerate(temperaturas_semana):
        suma = 0
        for temp in temps:
            suma += temp
        promedio = suma / len(temps)
        print(f"Semana {semana + 1}: Suma = {suma:.1f}, Promedio = {promedio:.1f}°C")


if __name__ == "__main__":
    suma_matriz_2d()