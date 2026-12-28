n, w = list(map(int, input().split()))
x = [0] * n
y = [0] * n
for i in range(n):
    x[i], y[i] = list(map(int, input().split()))
    x[i] -= 1

# yの昇順に並べたインデックス
idx = sorted(range(n), key=lambda i: y[i])

# r[i]: ブロックiがその列で下から何番目か(0始まり)
r = [0] * n
num = [0] * w
for i in idx:
    r[i] = num[x[i]]
    num[x[i]] += 1

# d[k]: 下からk段目が消える時刻
INF = 1001001001
d = [INF] * n
blocks = [[] for _ in range(n)]
for i in range(n):
    blocks[r[i]].append(i)
for i in range(n):
    if len(blocks[i]) != w:
        continue
    d[i] = max(y[j] for j in blocks[i])

q = int(input())
for _ in range(q):
    t, a = list(map(int, input().split()))
    a -= 1
    if d[r[a]] > t:
        print("Yes")
    else:
        print("No")