## リストの内包表記
squares = []

for x in range(5):
    squares.append(x ** 2)

print(squares) # [0, 1, 4, 9, 16]

# を次のように省略できるという話
squares = [x ** 2 for x in range(5)]
# [作りたい値 for 変数 in 繰り返すもの]で書く

# 条件も付けられる
# numsからxを1個ずつ取り出して，偶数ならxを残す
nums = [1, 2, 3, 4, 5, 6]
even = [x for x in nums if x % 2 == 0] #[2, 4, 6]

## 辞書内包表記
squares = {x: x ** 2 for x in range(5)}

{
    0: 0,
    1: 1,
    2: 4,
    3: 9,
    4: 16
}

## アンパック
a, b, c = [10, 20, 30]
x, y = (3, 5)

a, b = b, a # temp用意しなくていいんだ


a, *middle, b = [1, 2, 3, 4, 5]

a       # 1
middle  # [2, 3, 4] 残りをまとめて受け取れる
b       # 5

## sorted() 新しいリストを返す
nums = [5, 2, 8, 1]

result = sorted(nums) # [1, 2, 5, 8]

nums.sort() # はnumsそのものを変更する

# キーとソート
students = [
    ("Tanaka", 80),
    ("Suzuki", 95),
    ("Sato", 70)
]

sorted_students = sorted(
    students,
    key=lambda x: x[1] # 各要素の1番目，つまり点数を比較規準にする

)

# 降順なら
sorted(
    students,
    key=lambda x: x[1],
    reverse=True
)

# 検索
nums = [1, 3, 5, 7]
if 5 in nums:
    print("あります")

# 逆なら
if 5 not in nums:

# 文字列やdictでも
if "Python" in text:
if "math" in scores:


# any()は1つでもTrueならTrue
scores = [50, 40, 80]

print(any(score >= 60 for score in scores))

# all()は全部TrueでTrue
scores = [70, 80, 90]

print(all(score >= 60 for score in scores))

# min()やmax()にもkeyが使える
students = [
    ("A", 70),
    ("B", 90),
    ("C", 80)
]

best = max(students, key=lambda x: x[1])

print(best) # ("B", 90)

#なんでも省略すればいいってもんでもないね．以下収穫
[x ** 2 for x in nums]
[x for x in nums if x > 0]

{x: x ** 2 for x in nums}

a, b = b, a

sorted(data, key=lambda x: x[1])
max(data, key=lambda x: x[1])

x in values
x not in values

any(...)
all(...)