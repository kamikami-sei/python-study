# 第8回 Python Errors / Debugging / File

## エラーの読み方
Pythonでエラーが出たら、まずtracebackの一番下を見る。

```text
ZeroDivisionError: division by zero
```

- エラー名を確認する
- エラーメッセージを読む
- 発生した行を確認する
- 必要なら呼び出し元を上にたどる

## 主なエラー

### SyntaxError
```python
if x > 10
    print(x)
```

- Pythonの文法として解釈できない場合に発生
- `:`, `()`, `[]`, 引用符、インデントなどのミスで起こりやすい

### TypeError
```python
"10" + 5
```

- 型や型の組み合わせが不適切な場合に発生

### ValueError
```python
int("abc")
```

- 型としては受け取れるが、値の内容が不適切な場合に発生

```python
int("123")  # OK
int("abc")  # ValueError
```

### IndexError
```python
nums = [10, 20, 30]

print(nums[3])
```

- listなどで存在しないインデックスにアクセスした場合に発生

### KeyError
```python
scores = {
    "math": 90
}

print(scores["english"])
```

- dictに存在しないキーを直接指定した場合に発生

```python
scores.get("english", 0)
```

のように`get()`を使うと、キーがない場合の値を指定できる。

### ZeroDivisionError
```python
10 / 0
```

- 0で割った場合に発生

## try / except
```python
try:
    x = int(input("数字を入力: "))
    print(x)

except ValueError:
    print("整数を入力してください")
```

- `try`：まず実行する処理
- `except`：指定した例外が発生した場合の処理
- 可能な限り例外の種類を指定する

```python
except ValueError:
```

のように書く。

## 例外の内容を取得
```python
try:
    x = int("abc")

except ValueError as e:
    print(e)
```

- `as e`で例外オブジェクトを受け取れる
- デバッグ時にエラー内容を確認できる

## ファイルの読み込み
```python
with open("data.txt", "r") as f:
    text = f.read()
```

- `"r"`：read
- `with`を使うと自動でファイルを閉じてくれる
- 基本的に`with open(...) as f:`を使用する

## read() / readlines()
```python
with open("data.txt", "r") as f:
    text = f.read()
```

- `read()`：ファイル全体を1つの文字列として読む

```python
with open("data.txt", "r") as f:
    lines = f.readlines()
```

- `readlines()`：各行をlistとして読む

## 1行ずつ読み込む
```python
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
```

- ファイルは`for`で1行ずつ処理できる
- `strip()`で前後の空白や改行文字を除去できる

## ファイルへの書き込み
```python
with open("result.txt", "w") as f:
    f.write("Hello\n")
```

- `"w"`：書き込み
- 既存ファイルがある場合は上書きする

## ファイルへの追記
```python
with open("result.txt", "a") as f:
    f.write("Python\n")
```

- `"a"`：append
- 既存の内容を残したまま末尾に追加する

## ファイルモード

```text
"r" → 読み込み
"w" → 書き込み・上書き
"a" → 追記
```

## Encoding
```python
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()
```

- 文字コードを指定できる
- 日本語を扱う場合は`utf-8`を指定することが多い

## CSV
```text
name,age,score
Tanaka,20,80
Suzuki,21,90
```

- CSVは表形式データをカンマ区切りで保存する形式
- Kaggleでは`train.csv`や`test.csv`などを頻繁に扱う
- 実際のデータ分析ではpandasを使って読むことが多い

```python
import pandas as pd

df = pd.read_csv("train.csv")
```

## Cとの主な違い

- エラー発生時は例外として処理される
- `try / except`で例外処理を書ける
- `with open(...)`でファイルを安全に扱える
- `fclose()`を明示的に書かなくてもよい
- ファイルを`for`で直接1行ずつ処理できる
- CSVなどの表データはpandasで簡単に扱える