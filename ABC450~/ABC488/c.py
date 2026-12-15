N = int(input())
S = input()

sumup = [0]*(N+1)
ans = 5*10**5+1

for i in range(N):
    if S[i]=="1":
        sumup[i+1]=sumup[i]+1
    else:
        sumup[i+1]=sumup[i]

for i in range(1,N-sumup[-1]+2):
    l = sumup[i-1]
    r = sumup[i+sumup[-1]-1]
    ans = min(ans, sumup[-1]-(r-l))

print(ans)
