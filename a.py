import bisect

T = int(input())

for _ in range(T):
    N = int(input())
    S = list(map(int,input().split()))
    L,R = S[0],S[-1]
    sector = S[1:N-1]
    sector.sort()
    sector.insert(0,L)
    sector.append(R)
    # print(sector)
    pointer = 0 
    count = 2
    can = False
    while pointer < N:
        if (2*L) >= R:
            print(count)
            can = True
            break
        next_p = bisect.bisect_right(sector,(2*L))-1
        if next_p == pointer:
            break
        pointer = next_p
        L = sector[next_p]
        count += 1

    if (2*L) >= R and not can:
        print(count)
        continue
    if not can:
        print(-1)




# R<=2Siになったら終了

# 現在の要素と、右端の要素を比較する