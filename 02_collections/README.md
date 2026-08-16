# 第2回 Python Collections

## List
```python
scores = [85, 92, 78]
```

- インデックスは0始まり
- 要素の変更が可能
- `append()`：末尾に追加
- `pop()`：要素を取り出して削除
- `len()`, `sum()`, `max()`, `min()` が使える
- 負のインデックスやスライスも使える

```python
scores[-1]
scores[1:3]
```

## Tuple
```python
point = (3, 5)
```

- listに似ている
- 要素を変更できない

## Dictionary
```python
scores = {
    "数学": 90,
    "英語": 80
}
```

- `key: value` で管理
- キーで値にアクセスする

```python
scores["数学"]
```

- 既存キーへの代入 → 更新
- 新しいキーへの代入 → 追加
- `get()` を使うと、キーがない場合の値を指定できる

```python
scores.get("国語", 0)
```

## ネスト
```python
students = {
    "田中": {"数学": 90, "英語": 80},
    "鈴木": {"数学": 70, "英語": 95}
}

students["田中"]["英語"]
```

## Cとの主な違い

- Pythonのlistはサイズ可変
- 異なる型の値も同じlistに入れられる
- `append()`や`pop()`など便利な操作が用意されている
- dictを使うと、位置ではなく名前でデータを管理できる