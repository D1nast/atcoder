# https://atcoder.jp/contests/abc402/tasks/abc402_d
# 弦の中央から垂線を通して、角度が同じものが交わらない
# 半周の平行線は、和が異なる
# ちょうど(a+b)mod Nで平行な線が求められることがわかる

n,m = list(map(int,input().split()))

cnt = [0]*n
ans = m*(m-1)//2
for _ in range(m): 
    a,b = list(map(int,input().split()))
    cnt[(a+b)%n]+=1

for i in cnt:
    ans -= i*(i-1)//2

print(ans)
