# 第9回 NumPy Basics

## NumPyとは
```python
import numpy as np
```

- 数値計算を効率よく行うためのライブラリ
- Python標準のlistより、数値データの処理に向いている
- 機械学習・pandas・scikit-learnの土台として使われることが多い
- `np`という別名でimportするのが一般的

## ndarray
```python
a = np.array([1, 2, 3])
```

- NumPyの基本的な配列型
- 型は`numpy.ndarray`
- N-dimensional arrayの略

```python
print(type(a))
# <class 'numpy.ndarray'>
```

## listとの違い
Pythonのlistでは、

```python
a = [1, 2, 3]

print(a * 2)
# [1, 2, 3, 1, 2, 3]
```

NumPyでは、

```python
a = np.array([1, 2, 3])

print(a * 2)
# [2 4 6]
```

- NumPyでは配列全体に対して数値計算できる
- `for`文を書かずに各要素をまとめて処理できる

## 配列同士の演算
```python
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print(a + b)
# [11 22 33]
```

- 同じ位置の要素同士で計算される
- `+`, `-`, `*`, `/`などを配列全体に適用できる

## 2次元配列
```python
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

- 行列のような2次元データを扱える
- 入れ子のlistから作成できる

## shape / ndim / size
```python
print(a.shape)
# (2, 3)

print(a.ndim)
# 2

print(a.size)
# 6
```

- `shape`：各次元の大きさ
- `ndim`：次元数
- `size`：全要素数

```text
shape = (行数, 列数)
```

## インデックス
```python
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(a[0, 1])
# 20
```

- 2次元配列では`a[行, 列]`で指定できる

```python
a[0][1]
```

でも取得できるが、NumPyでは`a[0, 1]`が一般的。

## スライス
```python
print(a[:, 1])
# [20 50]
```

- `:`はその次元の全要素を意味する
- `a[:, 1]` → 全行の1列目
- `a[0, :]` → 0行目の全列

```python
print(a[0, :])
# [10 20 30]
```

## 基本的な集計
```python
a = np.array([1, 2, 3, 4, 5])

np.sum(a)
np.mean(a)
np.var(a)
np.std(a)
np.max(a)
np.min(a)
```

- 合計、平均、分散、標準偏差、最大値、最小値などを計算できる

配列自身から、

```python
a.sum()
a.mean()
a.max()
```

のように呼び出すこともできる。

## 配列の生成
```python
np.zeros(5)
```

```text
[0. 0. 0. 0. 0.]
```

```python
np.ones((2, 3))
```

- `zeros()`：0で埋めた配列
- `ones()`：1で埋めた配列

```python
np.arange(0, 10, 2)
```

```text
[0 2 4 6 8]
```

- `arange()`は`range()`に似ている
- NumPy配列を返す

## reshape()
```python
a = np.arange(6)

b = a.reshape(2, 3)
```

```text
[[0 1 2]
 [3 4 5]]
```

- 配列の形状を変更する
- 要素数は変更できない

```python
a.reshape(2, -1)
```

- `-1`を指定すると、その次元の大きさを自動計算してくれる

## 比較演算
```python
a = np.array([10, 20, 30, 40])

print(a >= 25)
```

```text
[False False  True  True]
```

- 比較演算を各要素に対してまとめて行える
- 結果はbool型の配列になる

## Boolean Indexing
```python
a = np.array([10, 20, 30, 40])

print(a[a >= 25])
# [30 40]
```

- 条件がTrueの要素だけを取り出せる
- データ分析で非常によく使う

```python
scores = np.array([45, 80, 72, 30, 95])

passed = scores[scores >= 60]
```

```text
[80 72 95]
```

## axis
```python
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

```python
np.sum(a, axis=0)
```

```text
[5 7 9]
```

- `axis=0`：行方向を集約する
- 列ごとの結果が残る

```python
np.sum(a, axis=1)
```

```text
[ 6 15]
```

- `axis=1`：列方向を集約する
- 行ごとの結果が残る

平均の場合も同じ。

```python
np.mean(a, axis=0)
np.mean(a, axis=1)
```

## Broadcasting
```python
a = np.array([1, 2, 3])

print(a + 10)
# [11 12 13]
```

- 配列とスカラーをまとめて計算できる
- NumPyが形状を合わせて計算してくれる

```python
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = np.array([10, 20, 30])

print(a + b)
```

```text
[[11 22 33]
 [14 25 36]]
```

- `b`が各行に自動的に適用される

## dtype
```python
a = np.array([1, 2, 3])

print(a.dtype)
```

- NumPy配列の要素の型を表す
- `int64`, `float64`などが使われる

```python
a = np.array([1, 2, 3.5])
```

整数と小数が混ざると、全体がfloatにそろえられる。

```python
print(a)
# [1.  2.  3.5]
```

## dtypeの指定
```python
a = np.array([1, 2, 3], dtype=float)
```

```text
[1. 2. 3.]
```

- 配列作成時に型を指定できる

## astype()
```python
a = np.array([1.2, 2.8, 3.5])

b = a.astype(int)
```

```text
[1 2 3]
```

- NumPy配列の型を変換できる

## 乱数
```python
rng = np.random.default_rng()
```

- NumPyで乱数生成器を作成できる

```python
rng.random(5)
```

- 0以上1未満の乱数を生成

```python
rng.integers(1, 7, size=5)
```

- 1以上7未満の整数乱数を5個生成

## Seed
```python
rng = np.random.default_rng(42)
```

- seedを固定すると乱数を再現できる
- 機械学習では実験結果の再現性のため重要

```python
random_state=42
```

のような指定も今後よく使う。

## 要素ごとの積
```python
a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])

print(a * b)
```

```text
[[ 5 12]
 [21 32]]
```

- `*`は行列積ではない
- 同じ位置の要素同士を掛ける

## 行列積
```python
print(a @ b)
```

```text
[[19 22]
 [43 50]]
```

- `@`は行列積
- 数学で扱う通常の行列積

```text
* → 要素ごとの積
@ → 行列積
```

`np.matmul(a, b)`でも行列積を計算できる。

## 内積
```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a @ b)
# 32
```

```text
1×4 + 2×5 + 3×6 = 32
```

- 1次元配列同士では`@`で内積を計算できる

## 転置
```python
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.T)
```

```text
[[1 4]
 [2 5]
 [3 6]]
```

- `.T`で転置できる
- `(2, 3)`の配列なら転置後は`(3, 2)`

## NumPyで特に重要なもの

```python
np.array()
shape
ndim
size

reshape()

a[:, 0]
a[a > 0]

np.mean()
np.sum()

axis=0
axis=1

dtype
astype()

broadcasting

a * b
a @ b

a.T
```

## Python標準listとの主な違い

- NumPy配列は数値計算向け
- 配列全体へ演算を適用できる
- 基本的に要素の型がそろっている
- `shape`で多次元配列の形を管理できる
- Boolean Indexingで条件による抽出が簡単
- `axis`を使って行・列ごとの集計ができる
- Broadcastingで異なる形状の配列を効率的に計算できる
- 行列演算を簡潔に記述できる