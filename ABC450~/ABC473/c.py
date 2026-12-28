from collections import defaultdict

n,k = list(map(int,input().split()))
a = list(map(int,input().split()))
dict = defaultdict(int)
ans = 0
for i in range(n): dict[a[i]]+=1
sorted_d = sorted(dict.items(),key=lambda x:x[1])
check = sorted_d[-1][1]

for i in reversed(range(len(sorted_d))): 
    if sorted_d[i][1] == check or sorted_d[i][1] ==check-1:
        ans += 1

print(ans)

# print(sorted_d)
# 