baris, kolom = map(int, input().split())
unsur = list(map(int, input().split()))

for i in range(baris):
    print(*unsur[i * kolom:(i + 1) * kolom])