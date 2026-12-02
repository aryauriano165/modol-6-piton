n = int(input())
unsur = list(map(int, input().split()))

print(*[unsur[i] * (i + 1) for i in range(n)])