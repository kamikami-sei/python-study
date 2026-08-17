# 第4回 Python Functions

## 関数の定義
```python
def add(a, b):
    return a + b
```

- `def`で関数を定義
- 引数・戻り値の型は基本的に書かない
- `{}`ではなくインデントで処理範囲を表す

```python
result = add(3, 5)
```

## 引数
```python
def greet(name):
    print(f"{name}さん、こんにちは")
```

- 関数に値を渡すときに使用
- 複数の引数を指定できる

## キーワード引数
```python
def introduce(name, age):
    print(f"{name}さんは{age}歳です")

introduce(age=20, name="田中")
```

- 引数名を指定して値を渡せる
- 指定すれば順番を変えてもよい

## デフォルト引数
```python
def greet(name, message="こんにちは"):
    print(f"{name}さん、{message}")
```

- 引数を省略したときの初期値を設定できる

```python
greet("田中")
greet("田中", "こんばんは")
```

## 複数の戻り値
```python
def calc(a, b):
    return a + b, a - b

x, y = calc(10, 3)
```

- 複数の値をまとめて返せる
- 実際にはtupleとして返される
- `x, y = ...`のようにアンパックできる

## スコープ
```python
x = 100

def test():
    x = 50
    return x
```

- 関数内で定義した変数はローカル変数
- 関数外の変数とは別に扱われる
- 外側の変数を書き換える`global`もあるが、基本的には乱用しない

## 関数を使うメリット

- 同じ処理を再利用できる
- 修正箇所をまとめられる
- 処理内容を関数名で表現できる
- コードを整理しやすい

## Cとの主な違い

- 引数や戻り値の型宣言が不要
- キーワード引数が使える
- デフォルト引数が使える
- 複数の値をtupleとして簡単に返せる
- 関数も変数に代入できる