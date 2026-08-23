a = [1, 2, 3]
b = a # コピーではなく同じもの指してる

b[0] = 100

print(a) # [100, 2, 3]
print(b) # [100, 2, 3]

b.append(4)
print(a) # [100, 2, 3, 4]

## mutableとimmutable
# mutableなもの
list
dict
set

# immutableなもの
int
float
str
bool
tuple

# id()を使うと識別用の値が返る
print(id(a))
print(id(b))

a is b # は同じオブジェクトか
a == b # は値が同じか

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b) True
print(a is b) False

## コピーしたいときは
b = a.copy()
b = list(a)
b = a[:]

# shallow copy 外側しかコピーにできてない
a = [
    [1, 2],
    [3, 4]
]

b = a.copy()

# deep copy 中身まで全部独立させたい
import copy

a = [
    [1, 2],
    [3, 4]
]

b = copy.deepcopy(a)

b[0][0] = 100

print(a) # [[1, 2], [3, 4]]
print(b) # [[100, 2], [3, 4]]

## 関数にlistを渡したとき

def add_value(values):
    values.append(100)

scores = [10, 20, 30]
add_value(scores)

print(scores) # [10, 20, 30, 100]
#関数の中でlistを変更すると，関数の外のlistも変わる
