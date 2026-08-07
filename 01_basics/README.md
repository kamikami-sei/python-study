## GitHub初心者なので使い方から
git add .
git commit -m "Initialize Python study repository"
git remote add origin git@github.com:kamikami-sei/python-study.git
git push -u origin main

## 変数

Pythonでは変数宣言時に型を書く必要がない．

C:
int x = 10;

Python:
x = 10;

Pythonでは実行時に型が決まるため，同じ変数に別の型の数値を代入することもできる．