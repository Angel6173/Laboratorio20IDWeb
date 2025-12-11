N = int(input("Ingrese N (>= 3): "))

if N < 3:
    print("No se puede generar la matriz. N debe ser >= 3.")
    exit()

matriz = [[0]*N for _ in range(N)]

num = 1
top, bottom = 0, N - 1
left, right = 0, N - 1

while top <= bottom and left <= right:
    for i in range(left, right + 1):
        matriz[top][i] = num
        num += 1
    top += 1

    for i in range(top, bottom + 1):
        matriz[i][right] = num
        num += 1
    right -= 1

    for i in range(right, left - 1, -1):
        matriz[bottom][i] = num
        num += 1
    bottom -= 1

    for i in range(bottom, top - 1, -1):
        matriz[i][left] = num
        num += 1
    left += 1

for fila in matriz:
    print(fila)
