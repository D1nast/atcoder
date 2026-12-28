# https://atcoder.jp/contests/abc477/tasks/abc477_c

import bisect
q = int(input())
s = input()
t = input()
query = []
pos = []
for _ in range(q): query.append(list(map(int,input().split())))

for i in range(len(s)-len(t)+1):
    for j in range(len(t)):
        k = i+j
        # 文字が含まれていないなら処理を中断
        if s[k] != t[j]:
            break
        # 最後の文字まで含まれているなら追加する
        if j==len(t)-1:
            pos.append(i)

for i in range(q):
    qi = query[i]
    get = bisect.bisect_left(pos,qi[0]-1)
    if get == len(pos):
        print("No")
        continue
    else:
        get = pos[get]
    # 範囲内ならOK
    if qi[0]-1 <= get and get+len(t)-1 <= qi[1]-1:
        print("Yes")
    else:
        print("No")
