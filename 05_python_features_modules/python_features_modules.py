import math

print(math.sqrt(16)) # 4.0
print(math.pi) # 3.141592...

# math.は，mathというモジュールの中にあるものを使うという意味

# 一部だけ持ってくることもできる
from math import sqrt

print(sqrt(16)) # これで使える

# 別名を付ける（as）
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

# 別の関数に関数を渡すこともできる
def add_one(x):
    return x + 1

def apply_function(func, x):
    return func(x)

print(apply_function(add_one, 10)) # 11

## lambda 短い関数をその場で作れる

def square(x):
    return x ** 2

square = lambda x: x ** 2
# lambda 引数: 戻り値　で書ける

# 次の処理はdefの方が読みやすいよ
def calculate_average(scores):
    return sum(scores) / len(scores)

# 以下のような処理なら略すのに向いてる
lambda x: x ** 2
lambda x: x + 1
lambda x: x > 0

# *args 引数の型が決まってない関数も作れる
def total(*args):
    return sum(args) # 関数内ではargはtuple

print(total(1, 2)) # 3
print(total(1, 2, 3, 4)) # 10

# **kwargs キーワード引数版，辞書(dict)になる
def show_profile(**kwargs):
    print(kwargs)

show_profile(name="Taro", age=20) # {'name': 'Taro', 'age': 20}みたいになる

# *や**は中身をばらして位置引数として渡す役割
calc(*nums)
calc(2, 3, 5)

show(**profile)
show(name="Taro", score=90)

# 同じ記号でも，受け取る側では「まとめる」渡す側では「展開する」という違い．
params = {
    "max_depth": 5,
    "random_state": 42
}

model = SomeModel(**params) # とすることが多い


