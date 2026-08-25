## Error
# SyntaxError 文法がおかしい．
:
()
[]
""
#インデント

# TypeError 型の組み合わせがおかしい．
x = "10"
y = 5

print(x + y) # str + intはできない
print(int(x) + y) # これでOK

age = input("age: ")
print(age + 1) # これもエラーだ

# IndexError listなどで，存在しない位置を指定したとき
nums = [10, 20, 30]

print(nums[3]) # 止めてくれる

# keyError dictに存在しないキーを直接指定した場合
scores = {
    "math": 90,
    "english": 80
}

print(scores["science"]) # KeyError: 'science'

# scores.get("science", 0)なら存在しないときに 0

## tracebackを読む
def calculate(x):
    return 100 / x

value = calculate(0)

# Traceback (most recent call last):
#   ...
#   value = calculate(0)
#   ...
#   return 100 / x
# ZeroDivisionError: division by zero ここをまずは見る

## try-except
x = int(input("数字を入力: ")) # strが来たらエラー

try: # とりあえずこの処理を実行する
    x = int(input("数字を入力: "))
    print(x)

except ValueError: # ValueErorが起きたらこっちを実行する
    print("整数を入力してください")

# Errorの種類を指定するべき
except ValueError:
except KeyError:

# as e Error内容の取得
try:
    x = int("hello")

except ValueError as e:
    print(e) # invalid literal for int() with base 10: 'hello'

## ファイル操作
f = open("data.txt", "r")

text = f.read()

print(text)

f.close()

# 実際には以下が一般的 withを使うと，処理終了時に自動でファイルを閉じてくれる．
with open("data.txt", "r") as f:
    text = f.read()

print(text)

# 書き込み　"w"は上書き
with open("result.txt", "w") as f:
    f.write("Hello Python")

# "a"は追記．append
with open("result.txt", "a") as f:
    f.write("New line\n")

# 1行ずつ読む，そのままforで回せる
with open("data.txt", "r") as f:
    for line in f:
        print(line)

# ただし末尾に\nが入ってるので line.strip()で除く
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip()) 


# ファイルの読み込み方
with open("data.txt", "r") as f:
    text = f.read() # 全体を1つの文字列として

with open("data.txt", "r") as f:
    lines = f.readlines() # 各行がリストに
# ["apple\n", "banana\n", "orange\n"]的な

# 日本語を扱うとき encoding = "utf-8"は方式指定
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()

## CSV (Comma-Separated Values)
# 行と列を持った表データを，カンマ区切りのテキストとして保存したもの
name,age,score
Tanaka,20,80
Suzuki,21,90
Sato,19,75

train.csv
test.csv
sample_submission.csv

#Python標準機能だけで処理することはあまりしない
import pandas as pd # pandas回で詳しく
df = pd.read_csv("train.csv")




