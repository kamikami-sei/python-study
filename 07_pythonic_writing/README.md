# 第7回 Pythonic Writing / Comprehension

## List Comprehension
```python
nums = [1, 2, 3, 4]

squares = [x ** 2 for x in nums]
```

- `for`と`append()`を簡潔に書ける
- 基本形は

```python
[作りたい値 for 変数 in 繰り返すもの]
```

## 条件付き内包表記
```python
nums = [1, 2, 3, 4, 5, 6]

even = [x for x in nums if x % 2 == 0]
```

- 条件に合う要素だけを取り出せる

```python
squares = [x ** 2 for x in nums if x % 2 == 0]
```

- 条件で絞ってから処理することもできる

## Dictionary Comprehension
```python
squares = {x: x ** 2 for x in range(5)}
```

- dictも内包表記で作れる
- `key: value`の形で指定する

## アンパック
```python
a, b, c = [10, 20, 30]
```

- 複数の値を複数の変数にまとめて代入できる

```python
a, b = b, a
```

- 一時変数なしで値を交換できる

```python
a, *middle, b = [1, 2, 3, 4, 5]
```

- `*`を使うと残りの要素をまとめて受け取れる

## sorted()
```python
nums = [5, 2, 8, 1]

result = sorted(nums)
```

- 並び替えた新しいlistを返す
- 元のlistは変更しない

```python
nums.sort()
```

- `.sort()`は元のlist自体を変更する

## key と lambda
```python
students = [
    ("A", 70),
    ("B", 90),
    ("C", 80)
]

result = sorted(
    students,
    key=lambda x: x[1]
)
```

- `key`で比較に使う値を指定できる
- `lambda x: x[1]`は各要素の1番目を比較に使う

```python
sorted(students, key=lambda x: x[1], reverse=True)
```

- `reverse=True`で降順

## min() / max() と key
```python
best = max(students, key=lambda x: x[1])
```

- `key`を使って最大・最小の基準を指定できる
- 全体を並べ替えずに最大・最小の1要素を取得できる

## in / not in
```python
nums = [1, 3, 5, 7]

if 5 in nums:
    print("あります")
```

- 要素が含まれているか確認できる

```python
if 2 not in nums:
    print("ありません")
```

- dictに対して使う場合はキーの存在を確認する

## any() / all()
```python
scores = [50, 40, 80]

any(score >= 60 for score in scores)
```

- `any()`：1つでもTrueならTrue

```python
scores = [70, 80, 90]

all(score >= 60 for score in scores)
```

- `all()`：すべてTrueならTrue

## Pythonicに書くときの注意

- 短く書くことより読みやすさを優先する
- 単純な処理は内包表記が便利
- 条件や処理が複雑なら普通の`for`文を使う

## Cとの主な違い

- `for + append()`を内包表記で簡潔に書ける
- 複数代入や値の交換が簡単
- `sorted()`や`max()`に`key`を指定できる
- `lambda`を比較条件などにその場で渡せる
- `in`で要素の存在確認を簡潔に書ける
- `any()`や`all()`で複数条件をまとめて判定できる