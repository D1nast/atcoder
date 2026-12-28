from collections import defaultdict

N = int(input())
A = list(map(int,input().split()))
Q = int(input())
add = defaultdict(int)
base = 0

for i in range(N):
    add[i+1] = A[i]

for i in range(Q):
    get = list(map(int,input().split()))
    if get[0]==1:
        add = defaultdict(int)
        base = get[1]
    elif get[0]==2:
        add[get[1]] += get[2]
    else:
        print(base+add[get[1]])



# 書く