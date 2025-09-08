def ejemplo_bucle_2d():
    matriz = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12]
    ]

    print("=== ITERACIÓN MATRIZ 2D ===")
    print("Matriz completa:")
    for fila in matriz:
        print(fila)

    print("\nIteración con índices:")
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(f"matriz[{i}][{j}] = {matriz[i][j]}")


if __name__ == "__main__":
    ejemplo_bucle_2d()