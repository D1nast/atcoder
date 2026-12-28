# DPの問題
# 上から始めた時の最大値としたから始めた時の最大値を比較して大きい方を答える

W = int(input())
S0 = 'S'+input()
S1 = 'S'+input()

dp = [[0]*(W+1) for _ in range(2)]

for i in range(1,W+1):
    for j in range(2):
        if j == 0:
            if S0[i]=='.':
                if S0[i-1]=='#':
                    dp[0][i] = max( dp[0][i],dp[0][i-1]+1 )
                dp[0][i] = max(dp[0][i],dp[1][i-1]+1)
            else:
                dp[0][i] = max(dp[0][i-1],dp[1][i-1])
        else:
            if S1[i]=='.':
                if S1[i-1]=='#':
                    dp[1][i] = max( dp[1][i],dp[1][i-1]+1 )
                dp[1][i] = max(dp[1][i],dp[0][i-1]+1)
            else:
                dp[1][i] = max(dp[0][i-1],dp[1][i-1])

print(max(dp[0][-1],dp[1][-1]))

# 上から始めた最大の数
# 下から始めた最大の数を比較する

# 上からスタートした時と下からスタートした時のDP

# dp[j] = dp[0][i-1]+1, dp[1][i-1]+1