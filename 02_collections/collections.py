# 配列は別の型でも入れられる
scores = [85, 92, 78]

print(scores[0])
print(scores[1])

print(scores) #　なら全て出力される


print(len(scores)) #長さ 
print(sum(scores)) 
print(max(scores))
print(min(scores))

# 負のインデックス
print(scores[-1]) # なら，最後の要素

# スライス
scores = [10, 20, 30, 40, 50]

print(scores[1:4])
# 結果は[20,30,40]
# 1番目から4番目未満まで

[start:stop:step]

scores[::-1] # なら逆順

# タプル　ほぼリストと同じだけど変更できない
point = (3, 5)

# 文字列（インデックスもスライスもできる）
word = "Python"

print(word[0]) # P
print(word[1]) # y
print(word[-1]) # n

# listの追加と削除
numbers = [10, 20, 30]

numbers.append(40) #末尾に追加 
print(numbers)

numbers.insert(1, 15) #1番目に挿入
numbers.remove(20) #値20を削除
numbers.pop(1) #インデックス1の要素を取り出して削除

# 検索
numbers = [10, 20, 30]

print(20 in numbers) # True
print(50 in numbers) # False

numbers.index(20) # その値のインデックスを返す
if 20 in numbers:
    print(numbers.index(20))

# 二次元リスト
scores = [
    [85, 92, 78],
    [70, 88, 95],
    [95, 76, 81]
]

# まさかのサイズ違いでも作れる
data = [
    [1, 2],
    [3, 4, 5],
    [6]
]

# 雑に作ると罠があるときも
a = [[0] * 3] * 3

# 辞書
scores = {
    "国語": 85,
    "数学": 92,
    "理科": 78
}
scores["数学"] # これで92
scores["数学"] # これで100に更新
scores["英語"] = 90 # これで追加

print(scores["社会"]) # 存在しない値はKeyErrorになる
scores.get("社会", 0) # 存在しないなら0を返せる

# 便利なもの
print(scores.keys()) #キー
print(scores.values()) #値
print(scores.items()) #キーと値のペア

students = {
    "佐藤": {
        "国語": 85,
        "数学": 92,
        "理科": 78
    },
    "鈴木": {
        "国語": 70,
        "数学": 88,
        "理科": 95
    }
}

students["鈴木"]["数学"] # 二次元配列的な，88

### 演習問題
#田中
#数学 90
#英語 80
#理科 85

#鈴木
#数学 70
#英語 95
#理科 88

##条件は
#外側は辞書
#各生徒のデータも辞書
#田中の英語を表示
#鈴木の数学を75に変更
#鈴木に「国語: 82」を追加
#最後に全体をprint

##自分の解答

Data = {
    "田中":{
        "数学": 90
        "英語": 80
        "理科": 85
    }
    "鈴木":{
        "数学": 70
        "英語": 95
        "理科": 88
    }
}

print(Data["田中"]["英語"])

Data["鈴木"]["数学"] = 75
Data["鈴木"]["国語"] = 82

print(Data)

## 修正版

data = {
    "田中": {
        "数学": 90,
        "英語": 80,
        "理科": 85
    },
    "鈴木": {
        "数学": 70,
        "英語": 95,
        "理科": 88
    }
}

print(Data["田中"]["英語"])

Data["鈴木"]["数学"] = 75
Data["鈴木"]["国語"] = 82

print(Data)
