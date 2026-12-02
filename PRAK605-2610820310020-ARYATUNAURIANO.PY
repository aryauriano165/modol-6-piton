def baca_matriks(n):
    angka = []
    while len(angka) < n * n:
        angka += list(map(int, input().split()))
    return [angka[i * n:(i + 1) * n] for i in range(n)]


n = int(input())

print("Matriks A", end=" ")
A = baca_matriks(n)

print("Matriks B", end=" ")
B = baca_matriks(n)

C = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        for k in range(n):
            C[i][j] += A[i][k] * B[k][j]

print("Matriks AXB ")
for i in range(n):
    print(*C[i])