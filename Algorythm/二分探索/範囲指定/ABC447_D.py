# https://atcoder.jp/contests/abc447/tasks/abc447_d
# bisect(配列,値,開始位置,終了位置)
# 開始位置は範囲外でも可
# 終了位置はデフォルトではlen(arr)

from bisect import bisect_right
s=input()
a,b,c=[],[],[]
for i in range(len(s)):
    if s[i]=="A":
        a.append(i)
    elif s[i] == "B":
        b.append(i)
    else:
        c.append(i)

ans = 0
left_b=0
left_c=0

for ai in a:
    bi = bisect_right(b,ai,left_b)
    if bi < len(b):
        ci = bisect_right(c,b[bi],left_c)
        left_b = bi+1
        if ci < len(c):
            ans +=1
            left_c = ci+1
        else:
            break
    else:
        break

print(ans)
# print(a,b,c)
