# マップ診断（読み取り専用の公開ページ）

BEZEL / LAKSHIMI 8店舗のGoogleマップ（GBP）の状態を見るだけのページ。
記入はできない。数字は index.html に焼き込んである。

## 更新のしかた

1. Claude に「マップ診断のページを更新して」と言う
2. Claude がアーティファクトのデータベースを書き出して `build.py` を回す
3. `git add -A && git commit && git push`

手で回すときは:

    python3 -I build.py <records.txt> <acts.txt>

`template.html` が画面の中身、`index.html` は build.py が作る成果物。
**template.html を直して、index.html は直さない。**
