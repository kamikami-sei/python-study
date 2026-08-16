## 条件文
score = 80

if score >= 60:
    print("pass") # インデントが範囲

print("終了")

# elifを使う
score = 75

if score >= 80:
    print("A")
elif score >= 60:
    print("B")
else:
    print("C")

# 論理演算子は英語
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("入場できます")

# Trueとか書かなくても実行される
name = "Seiya"

if name:
    print("名前があります") # これが通る

# 以下はFalse扱い
0
""
[]
{}
None

# ループ処理
for i in range(0, 10, 2): # range(start, stop, step)
    print(i)

numbers = [10, 20, 30]

# for文は添字を経由せず要素そのものを直接取り出せる
for number in numbers:
    print(number)

# 一応これでも動く
for i in range(len(numbers)):
    print(numbers[i])

# インデックスも値も両方ほしいとき
for i, number in enumerate(numbers):
    print(i, number)

# 2つのlistを同時に回すならzip()
names = ["田中", "鈴木", "佐藤"]
scores = [80, 90, 70]

for name, score in zip(names, scores):
    print(name, score)

# 辞書も回す
scores = {
    "数学": 90,
    "英語": 80,
    "理科": 85
}

for subject, score in scores.items():
    print(subject, score)

# breakとcontinueの違い
for i in range(5):
    if i == 2:
        continue # これなら2だけ飛ばす
    print(i)

for score in scores #値だけほしい
for i, score in enumerate(scores) #何番目かもほしい
for subject, score in scores.items(): #辞書用
    print(subject, score)

# while文
count = 0

while count < 3:
    print(count)
    count += 1 # インクリメントない

# 条件満たすまでループ
while True:
    x = int(input("正の数を入力: "))

    if x > 0:
        break

