# 第5回 Python Features / Modules

## import
```python
import math

print(math.sqrt(16))
```

- モジュールやライブラリの機能を利用する
- `モジュール名.機能名`でアクセスする

## from ... import ...
```python
from math import sqrt

print(sqrt(16))
```

- モジュールの一部だけを取り込める
- 取り込んだ名前を直接使用できる

## as
```python
import numpy as np
import pandas as pd
```

- モジュールに別名を付けられる
- `np`, `pd`などはよく使われる慣習

## 関数を値として扱う
```python
def add(a, b):
    return a + b

f = add
print(f(2, 3))
```

- 関数そのものを変数に代入できる
- `add`は関数そのもの
- `add()`は関数を実行した結果

## lambda
```python
square = lambda x: x ** 2
```

- 短い関数を簡潔に書ける
- 複雑な処理は通常の`def`の方が読みやすい

```python
lambda x: x + 1
```

## *args
```python
def total(*args):
    return sum(args)
```

- 複数の位置引数をまとめて受け取れる
- 関数内ではtupleになる

```python
total(1, 2, 3)
```

## **kwargs
```python
def show(**kwargs):
    print(kwargs)
```

- 複数のキーワード引数をまとめて受け取れる
- 関数内ではdictになる

```python
show(name="Taro", score=90)
```

## 引数の展開
```python
nums = (2, 3, 5)
calc(*nums)
```

- `*`：listやtupleの中身を位置引数として展開する
- `**`：dictの中身をキーワード引数として展開する

```python
params = {
    "name": "Taro",
    "score": 90
}

show(**params)
```

## Cとの主な違い

- `#include`ではなく`import`を使用する
- モジュールに`as`で別名を付けられる
- 関数そのものを値として扱える
- `lambda`で無名関数を書ける
- `*args`で可変長の位置引数を受け取れる
- `**kwargs`で可変長のキーワード引数を受け取れる