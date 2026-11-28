# https://atcoder.jp/contests/abc486/tasks/abc486_d
# 解き直し
n = int(input())
inf = 10**18
dp = [[ inf for _ in range(n+1)] for _ in range(n+1)]
for i in range(n+1): dp[i][0]=0;dp[i][1]=0

for i in range(1,n+1):
    # print("-----",i,"-----")
    l,p = list(map(int,input().split()))
    # レベルアップできる範囲を超えるモンスターは無視
    if i == n:
        if l <= n and dp[i-1][l]!=inf:
            print(dp[i-1][l]+p)
        else:
            print(-1)
    if l > n:
        for j in range(1,n+1): dp[i][j]=dp[i-1][j]
        continue
    for j in range(1,n+1):
        if j>l :
            if dp[i-1][j-1] != inf:
                dp[i][j] = min( dp[i-1][j-1]+p, dp[i-1][j])
        else:
            dp[i][j] = dp[i-1][j]