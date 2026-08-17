# 関数の定義方法
def add(a, b): # 戻り値の型は書かない
    return a + b

result = add(3, 5)
print(result)

# 引数なし，戻り値なし
def greet():
    print("こんにちは")

# キーワード引数
def introduce(name, age):
    print(f"{name}さんは{age}歳です")

introduce("田中", 20) # 普通はこれだけど
introduce(age=20, name="田中") #  でもOK,つまり引数名を明示すれば順番を変えられる．

# デフォルト引数：変更されなければそのまま
def greet(name, message="こんにちは"):
    print(f"{name}さん、{message}")

greet("田中") # なら，田中さん、こんにちは
greet("田中","こんばんは") # なら，田中さん、こんばんは

# 複数戻り値的な運用が簡単

def calc(a, b):
    return a + b, a - b # turpleを一つ返してる

x, y = calc(10, 3) # アンパック

print(x)
print(y)

# (13, 7)とか
# <class 'tuple'>的なイメージ

# スコープ
x = 10 # グローバル変数

def test():
    y = 20 # ローカル変数
    print(x)
    print(y)

test()

# 関数も値として扱える

def add(a, b):
    return a + b

f = add

print(f(2, 3))

