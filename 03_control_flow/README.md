# 第3回 Python Control Flow

## 条件分岐
```python
score = 75

if score >= 80:
    print("A")
elif score >= 60:
    print("B")
else:
    print("C")
```

- `if`：条件が真のとき実行
- `elif`：追加の条件分岐
- `else`：どの条件にも当てはまらない場合
- 上から順に判定し、最初に真になった処理だけ実行される
- Pythonではインデントが文法の一部

## 論理演算子
```python
if score >= 60 and attendance >= 70:
    print("pass")
```

- `and`：かつ
- `or`：または
- `not`：否定

## for
```python
for i in range(5):
    print(i)
```

- 繰り返し処理に使う
- `range(5)` → `0, 1, 2, 3, 4`
- `range(start, stop, step)` の形でも使える

## listの繰り返し
```python
scores = [80, 90, 70]

for score in scores:
    print(score)
```

- インデックスではなく要素を直接取り出せる
- インデックスが不要ならこの書き方が自然

## enumerate
```python
for i, score in enumerate(scores):
    print(i, score)
```

- インデックスと要素を同時に取得できる

## zip
```python
names = ["田中", "鈴木"]
scores = [80, 90]

for name, score in zip(names, scores):
    print(name, score)
```

- 複数のlistを対応させて同時に繰り返せる

## Dictionaryの繰り返し
```python
scores = {
    "数学": 90,
    "英語": 80
}

for subject, score in scores.items():
    print(subject, score)
```

- `.items()`でキーと値を同時に取得できる

## break / continue
```python
for i in range(10):
    if i == 5:
        break
```

- `break`：ループを終了
- `continue`：その回だけ処理を飛ばす

## while
```python
count = 0

while count < 3:
    print(count)
    count += 1
```

- 条件が真の間、繰り返す
- 回数が決まっている処理は`for`
- 条件が満たされるまで続ける処理は`while`

## Cとの主な違い

- `{}`ではなくインデントで処理範囲を表す
- `&&`, `||`, `!`ではなく`and`, `or`, `not`
- `for x in list`で要素を直接取り出せる
- `enumerate()`でインデックスと要素を同時に取得できる
- `zip()`で複数のlistを同時に扱える
- `i++`は使えず、`i += 1`と書く