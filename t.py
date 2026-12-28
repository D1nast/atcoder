T = int(input())
for _ in range(T):
    n,h = list(map(int,input().split()))
    cur_l,cur_u = h,h
    for _ in range(n):
        t,l,u = list(map(int,input().split()))
        cur_l = max(abs(cur_l-t),l)
        cur_u = 