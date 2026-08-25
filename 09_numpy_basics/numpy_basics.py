#超基本
import numpy as np

a = np.array([1, 2, 3])

print(a) #[1 2 3]　カンマつかないんや
print(type(a)) # <class 'numpy.ndarray'>

# ndarray は N-dimensional array

# Pythonのlistは
a = [1, 2, 3]
print(a * 2) #[1, 2, 3, 1, 2, 3]

# Numpyのlistは
a = np.array([1, 2, 3])

print(a * 2) #[2 4 6] 全然違うね

# a+bで勝手に各要素同士を計算してくれる

#二次元配列
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.shape) #(2, 3) shape = (行数, 列数)
print(a.ndim) #2 次元数
print(a.size) #6 全要素数

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

a[0][1]
a[0, 1] # こっちが一般的

a[:, 1] #スライスもできる，全行の1列目, [20 50]
a[0, :] #0行目の全列，[10 20 30]

## 関数が大量にある
a = np.array([1, 2, 3, 4, 5])

print(np.mean(a))
print(np.sum(a))
print(np.max(a))
print(np.min(a))

np.mean(a) # 平均
np.var(a) # 分散
np.std(a) # 標準偏差

# 配列生成
import numpy as np
a = np.zeros(5) # [0. 0. 0. 0. 0.]

a = np.zeros((2, 3)) 
# [[0. 0. 0.]
#  [0. 0. 0.]]

np.ones((2, 3)) # 全部 1
np.arange(0, 10, 2) #[0 2 4 6 8]

# reshape()で形を変えられる，ただし，要素数合わないとダメ
a = np.arange(6) # [0 1 2 3 4 5]
b = a.reshape(2, 3) 
# [[0 1 2]
#  [3 4 5]]

a.reshape(2, -1) # -1は，Numpyに自動計算させる

# 要素ごとの比較
a = np.array([10, 20, 30, 40])

print(a >= 25) # [False False  True  True] 各要素ごとに判定してくれる

a[a >= 25] #とするとブールインデックス [30, 40]

# axis
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

np.sum(a) #なら全部足して21
np.sum(a, axis = 0) # [5 7 9]　列方向に足す
np.sum(a, axis = 1) # [6 15] 行方向に足す

# ブロードキャスト(broadcasting)
a = np.array([1, 2, 3])

print(a + 10) # [11 12 13] って自動で考えてくれる

# dtype
a = np.array([1, 2, 3])

print(a.dtype) # int64 1つのlist内では同じ型にそろえて扱う

a = np.array([1, 2, 3.5])

print(a) # [1.  2.  3.5]
print(a.dtype) # float64

a = np.array([1, 2, 3], dtype=float) # [1. 2. 3.]

a = np.array([1.2, 2.8, 3.5])
b = a.astype(int) # [1 2 3] キャスト的な

# 乱数生成器
rng = np.random.default_rng()

rng.random(5) # 0以上1未満の乱数5個

# サイコロ5個
rng.integers(1, 7, size=5) # [2 6 1 4 4]

# seed
rng = np.random.default_rng(42) # 42がシード　random_state=42

# 行列演算
a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])

a * b # 要素ごとの積
# [[ 5 12]
#  [21 32]]

a @ b # マジの行列積
# [[19 22]
#  [43 50]]
np.matmul(a, b) # 同じことできる

a.T # 転置できる
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.T)
# [[1 4]
#  [2 5]
#  [3 6]]

#内積
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a @ b) # 32