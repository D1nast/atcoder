# https://atcoder.jp/contests/abc283/tasks/abc283_d

get = input()
stack = []
st = set()

for i in range(len(get)):
    if get[i] in st:
        print('No')
        exit()

    stack.append(get[i])
    if get[i]!='(' and get[i] != ')':
        st.add(get[i])

    if stack[-1]==')':
        while stack:
            c = stack.pop()
            if c =='(':
                break
            if c != ')':
                st.remove(c)

print("Yes")

# )が来た時の、文字列を削除する