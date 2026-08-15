name = "Seiya"
math = 82
english = 91

print(name)
print(math)
print(english)

# typeは型を明らかにできる
print(type(math))

# 演算子
# /は普通の割り算，
# //は商の整数部分
# %は余り
# **は累乗

int     # 整数（かなり大きい整数も扱える）
float   # 小数
str     # 文字列
bool    # True / False

a = 3 / 3
b = 3 // 3

print(a)
print(type(a)) # float型

print(b)
print(type(b)) # int型


age = 20
print("age = " + age) # str + intはできない
print("age = " + str(age)) # これならできる

# f-stringとかいう便利グッズ
print(f"age = {age}")

# 例えば
name = "Seiya"
score = 92
print(f"{name}の点数は{score}点です") # 変数は{}に書けばいい

# bool
is_passed = True
is_raining = False

# 入力は必ずstr型になってしまう
a = input("a: ")
b = input("b: ")

print(a + b) # ではなく

a = int(input("a: ")) # この形式で
b = int(input("b: ")) # この形式で

print(a + b)

# 演習問題
# 名前を入力
#国語の点数を入力
#数学の点数を入力
#英語の点数を入力

#合計点を計算
#平均点を計算

#最後に、○○さんの合計点は○点です
#平均点は○点ですと表示

name = input("名前：")
kokugo = int(input("国語："))
math = int(input("数学："))
english = int(input("英語："))

total = kokugo + math + english
average = float(total) / 3.0

print(f"{name}さんの合計点は{total}点です")
print(f"平均点は{average}点です")

# 模範
student_name = input("名前：")
japanese_score = int(input("国語："))
math_score = int(input("数学："))
english_score = int(input("英語："))

total_score = japanese_score + math_score + english_score
average_score = total_score / 3

print(f"{student_name}さんの合計点は{total_score}点です")
print(f"平均点は{average_score}点です")