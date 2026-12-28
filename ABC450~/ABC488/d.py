# ダブリングの問題
# P[P[i]]を繰り返すことで、2^N回移動する

N = int(input())
P = [int(s) - 1 for s in input().split()]
for _ in range(20):
    for x in P:
        print(x)
    P = [P[x] for x in P]
    print(P)
C = [0] * N
for p in P:
    C[p] += 1
ans = sum(c * (c - 1) // 2 for c in C)
print(ans)
