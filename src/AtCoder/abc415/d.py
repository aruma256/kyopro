N, M = map(int, input().split())

lose_required = []
for _ in range(M):
    a, b = map(int, input().split())
    lose_required.append((a-b, a))

lose_required.sort()

bottle = N
score = 0
for lose, required in lose_required:
    # while bottle >= required:
    #     bottle -= lose
    #     score += 1
    if bottle >= required:
        times = (bottle - required) // lose + 1
        bottle -= lose * times
        score += times

print(score)
