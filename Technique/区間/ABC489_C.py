# https://qiita.com/_ken_/items/25cede552e3e325b9ef1
# 半開区間の問題
# 閉区間=端を含む   []で表す
# 開区間=端を含まない　()で表す

import bisect

n, q = map(int, input().split())
L = []
R = []
for _ in range(n):
    l, r = list(map(int, input().split()))
    L.append(l)
    R.append(r)

L.sort()
R.sort()
out = []
for _ in range(q):
    s, e = list(map(int, input().split()))
    before = bisect.bisect_right(R, s)        # R <= S
    after = n - bisect.bisect_left(L, e)      # L >= E
    out.append(before + after)
print("\n".join(map(str, out)))