n,k =list(map(int,input().split()))
s = input()

get = []
ans = 0
# 最初の開始位置を設定
for i in range(k):
    status = False
    # print("------i:",i,"-----")
    # K間隔で見ていく
    for j in range(i,n,k):
        if s[j] == "o":
            if not status:
                ans +=1
                status = True
        else:
            status = False

print(ans)

# oo.ooo
# oo.o.o

# o.o...o.o.o

# ランプを点灯したら、続けられるところまで続ける。
# OFFからONになる状態の時に、回数に加算される
# oだったら+1と状態をTrue
# .だったら状態をFalse



# 0から2毎にマスを確認する
    # ランプが見つかったら[スタート,i-2]をappend
# 1から2毎にマスを確認する
    # 同様

# 0,1の配列の要素数を数えて答える

# Sの文字数が奇数の場合
    # 0：S//2+1
    # 1：S//2
# Sの文字数が偶数の場合
    # 0：S//2
    # 1：S//2