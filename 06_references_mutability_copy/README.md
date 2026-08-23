# 第6回 Python References / Mutability / Copy

## 代入と参照
```python
a = [1, 2, 3]
b = a
```

- `b = a`はlistのコピーではない
- `a`と`b`は同じlistオブジェクトを参照する

```python
b.append(4)

print(a)
# [1, 2, 3, 4]
```

## Mutable / Immutable

### Mutable
- list
- dict
- set

要素や中身を変更できる。

```python
a = [1, 2, 3]
a[0] = 100
```

### Immutable
- int
- float
- str
- bool
- tuple

オブジェクトそのものは変更できない。

```python
x = 10
x = 20
```

これは`10`を書き換えたのではなく、`x`の参照先を`20`に変更している。

## == と is
```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True
print(a is b)  # False
```

- `==`：値が等しいか
- `is`：同じオブジェクトか

## copy
```python
a = [1, 2, 3]
b = a.copy()

b.append(4)
```

- `.copy()`で別のlistを作れる
- 元のlistとは独立する

```python
print(a)
# [1, 2, 3]

print(b)
# [1, 2, 3, 4]
```

## Shallow Copy
```python
a = [
    [1, 2],
    [3, 4]
]

b = a.copy()
```

- `.copy()`は外側だけをコピーする
- 入れ子のlistは同じオブジェクトを参照する

```python
b[0][0] = 100

print(a)
# [[100, 2], [3, 4]]
```

## Deep Copy
```python
import copy

b = copy.deepcopy(a)
```

- 入れ子の中まで独立してコピーする
- 元データを完全に独立させたい場合に使う

## 2次元listの注意
```python
a = [[0] * 3] * 3
```

この書き方では、同じ内側listを複数回参照してしまう。

```python
a[0][0] = 1

print(a)
# [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

独立したlistを作る場合は、

```python
a = [[0] * 3 for _ in range(3)]
```

とする。

## 関数と参照
```python
def add_value(values):
    values.append(100)

scores = [10, 20, 30]
add_value(scores)
```

- listを関数に渡すと、同じオブジェクトが参照される
- `append()`などで中身を変更すると、関数外にも影響する

```python
print(scores)
# [10, 20, 30, 100]
```

一方、

```python
def change(values):
    values = [100, 200]
```

は、関数内の`values`の参照先を変えるだけなので、元のlistには影響しない。

## Cとの主な違い

- Pythonではポインタを明示的に宣言しない
- `&`や`*`でアドレスを直接操作しない
- 変数はオブジェクトを参照していると考える
- `=`はオブジェクトのコピーとは限らない
- mutableなオブジェクトは参照先を通して変更できる
- `.copy()`と`deepcopy()`でコピー方法を使い分ける