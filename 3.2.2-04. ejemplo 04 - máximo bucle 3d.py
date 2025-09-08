def maximo_bucle_3d():
    temperaturas_ciudades = [
        [  # Quito
            [8.5, 9.2, 10.1, 11.3, 12.0, 10.5, 9.8],
            [9.0, 9.8, 10.7, 11.9, 12.5, 11.0, 10.2],
            [9.5, 10.3, 11.2, 12.4, 13.0, 11.5, 10.7]
        ],
        [  # Guayaquil
            [25.3, 26.1, 27.5, 28.8, 29.2, 27.8, 26.5],
            [26.0, 26.8, 28.2, 29.5, 30.0, 28.5, 27.2],
            [26.5, 27.3, 28.7, 30.0, 30.5, 29.0, 27.8]
        ]
    ]

    ciudades = ["Quito", "Guayaquil"]

    print("=== MÁXIMO CON BUCLE 3D ===")

    for i, ciudad in enumerate(ciudades):
        max_temp = -float('inf')
        for semana in temperaturas_ciudades[i]:
            for temp in semana:
                if temp > max_temp:
                    max_temp = temp
        print(f"Máxima temperatura en {ciudad}: {max_temp}°C")


if __name__ == "__main__":
    maximo_bucle_3d()