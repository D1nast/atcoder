n = int(input())
a = list(map(int,input().split()))
sum = [[0,0] for _ in range(n+1)] 
pointer = [0]*(n+1)

tmp = 0
# 累積和の作成
for i in range(n):
    tmp += a[i]
    sum[i+1][0] = min(sum[i][0],tmp)
    sum[i+1][1] = max(sum[i][1],tmp)

ans = sum[-1][1] - sum[-1][0]+1
print(sum)
# 各iを選んで符号を反転させた時
# for i in range(n):
    
        


# 2Ai平行移動する
# [-2,0],[-2,1],[-2,1]

# i時点での累積和と、変更後の末尾の累積和で比較する


# 変更する前では値は変わらない
# 変更前後の最小値・最大値を確認する
