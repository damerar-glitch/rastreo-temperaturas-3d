def ejemplo_bucle_3d():
    matriz_3d = [
        [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12]
        ],
        [
            [13, 14, 15, 16],
            [17, 18, 19, 20],
            [21, 22, 23, 24]
        ]
    ]

    print("=== ITERACIÓN MATRIZ 3D ===")

    for capa in range(len(matriz_3d)):
        print(f"\nCapa {capa + 1}:")
        for fila in range(len(matriz_3d[capa])):
            for columna in range(len(matriz_3d[capa][fila])):
                valor = matriz_3d[capa][fila][columna]
                print(f"matriz[{capa}][{fila}][{columna}] = {valor}")


if __name__ == "__main__":
    ejemplo_bucle_3d()