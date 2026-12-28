# https://atcoder.jp/contests/abc452/tasks/abc452_d
# 貪欲法と二分探索の合わせ技の問題
# Liから始まり、Rをどこまで広げられるかを確認する
# Tiの文字が出現する位置を配列に格納して、二分探索する
# bisectは配列が空でもエラーにならない。0が返る

import bisect
s = input()
t = input()
ans = 0
# Tの文字がSに出現するindを格納するための辞書
dict = {t[i]:[] for i in range(len(t)) }
for i in range(len(s)): # Siの文字が存在するなら
    if s[i] in dict: dict[s[i]].append(i)

for l in range(len(s)):
    tmp = l
    for j in range(len(t)):
        if j>0: tmp +=1
        # Ti文字の位置を探る
        r = bisect.bisect_left(dict[t[j]],tmp)
        # rが範囲内の場合
        if r < len(dict[t[j]]):
            tmp = dict[t[j]][r]
        # rが範囲外の場合
        else:
            tmp = len(s)
        r = tmp
        # print("r",r,"l",l,"tmp",tmp)
    ans += r-l
    # print(ans)

print(ans)