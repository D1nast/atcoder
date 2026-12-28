import itertools
from collections import deque

N, M, Y = list(map(int, input().split()))
P = list(map(int, input().split()))
graph = [[] for _ in range(N+1)]

for i in range(M):
    u, v, c = list(map(int, input().split()))
    graph[u].append((v, c))
    graph[v].append((u, c))

INF = 500000000
ans = INF

# シールを購入する全ての組み合わせを試す
for i in range(1, 9):
    for pair in itertools.combinations(range(8), i):
        price = 0
        sets = set()
        for j in pair:
            price += P[j]
            sets.add(j+1)
        if price > Y:
            continue

        dist = [-1] * (N+1)
        dist[1] = 0
        queue = deque([1])
        while queue:
            pos = queue.popleft()
            for next_node, c in graph[pos]:
                if c in sets and dist[next_node] == -1:
                    dist[next_node] = dist[pos] + 1
                    queue.append(next_node)

        if dist[N] != -1:
            ans = min(ans, dist[N])

print(ans if ans != INF else -1)