# 訪問管理,訪問中のマス,マスの配列,各マスの答え,最終到達マス
# 最終的に到達したマスを答えにしたい
# 再帰は５０万ループまでしかいけない
import sys
sys.setrecursionlimit(10**6)

def dfs(visited,i,a,ans,final):
    visited[i] = True
    if not visited[a[i]]:
        final["ans"]=a[i]
        dfs(visited,a[i],a,ans,final)
    else:
        final["ans"]=ans[a[i]]

    ans[i]=final["ans"]

n = int(input())
a = [0] + list(map(int,input().split()))
ans = {i+1:i+1 for i in range(n)}
# ans = defaultdict(int)
visited = {i+1:False for i in range(n)}

for i in range(n):
    i += 1
    if not visited[i]:
        dfs(visited,i,a,ans,final={"ans":i})

get = []
for k,v in ans.items():get.append(v)
print(" ".join(map(str,get)))
