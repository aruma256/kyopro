from functools import cache

T = int(input())
for _ in range(T):
    N = int(input())
    S = "0" + input()
    if S[-1] == "1":
        print("No")
        continue

    @cache
    def dfs(bits):
        if bits == 0:
            return True
        b = 1
        while b <= bits:
            if b & bits:
                next_bits = bits ^ b
                if S[next_bits]=="0" and dfs(next_bits):
                    return True
            b <<= 1
        return False

    if dfs((1 << N) - 1):
        print("Yes")
    else:
        print("No")

