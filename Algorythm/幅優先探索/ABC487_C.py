# 周囲の探索を行い、次のマスに

from collections import deque

N = int(input())
grid =[]
visited = [[False]*N for _ in range(N)]
count = [ [0]*N for _ in range(N)]
Q = deque()
for i in range(N):grid.append(list(map(int,input().split())))

# マスの数字,位置
Q.append([grid[0][0],[0,0],1])
visited[0][0] = True
while Q:
    num,pos,eaten = Q.popleft()
    count[pos[0]][pos[1]] = eaten

    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ni, nj = pos[0] + di, pos[1] + dj
        if 0 <= ni < N and 0 <= nj < N:
            # 偶数回の食
            if (eaten+1)%2==0:
                if grid[ni][nj] < num and not visited[ni][nj]:
                    visited[ni][nj] = True
                    Q.append([grid[ni][nj],[ni,nj],eaten+1])

            # 奇数回の移動
            else:
                if grid[ni][nj] > num and not visited[ni][nj]:
                    visited[ni][nj] = True
                    Q.append([grid[ni][nj],[ni,nj],eaten+1])

print(count[-1][-1] if count[-1][-1]>0 else -1)
# print("count",count,"visited",visited,"grid",grid)