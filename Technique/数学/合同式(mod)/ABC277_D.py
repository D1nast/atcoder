# 繋がりを見つける問題
# Ai < M なので、配列を複製して２周すればOK
# https://atcoder.jp/contests/abc277/tasks/abc277_d

import sys
sys.setrecursionlimit(10**6)

def dfs(visited,pos,A,tmp,block,end,M):
    visited[pos] = True
    # 隣が条件を満たす場合
    if pos+1 < end and A[pos+1] - A[pos] <= 1:
        dfs(visited,pos+1,A,tmp+(A[pos+1])%M,block,end,M)
    else:
        block.append(tmp)
        return 

N,M = list(map(int,input().split()))
A = list(map(int,input().split()))
A.sort()
ans = sum(A)
A2 = A.copy()
for i in range(N): 
    A2[i]+=M
    A.append(A2[i])

visited = [False for _ in range(N*2)]
block = []

for i in range(N):
    if not visited[i]:
        dfs(visited,i,A,A[i],block,i+N,M)

print(ans - max(block))
# print(A,block)