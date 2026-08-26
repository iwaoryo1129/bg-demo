# アニメーションと GIF の書き出し

- `flow-animation.html` … 3コマ版（塗布 → 浸透 → 反応）4秒ループ
- `flow-animation-5step.html` … 5コマ版（塗布 → 浸透 → 結合 → 排出・整列）5秒ループ

どちらも 1 つの `requestAnimationFrame` タイムラインで動いていて、
`#seek` スライダーで任意の時刻にスクラブできます。GIF はその仕組みを使って
1 フレームずつキャプチャして作ります。

```bash
# 1. フレームを書き出す（Playwright + Chromium）
node tools/capture-frames.js <html> <秒数> [fps] [出力先]
node tools/capture-frames.js flow-animation-5step.html 5 20 /tmp/frames

# 2. GIF にまとめる（Pillow）
python3 tools/build-gif.py <幅> <色数> <出力.gif> [fps] [フレーム置き場]
python3 tools/build-gif.py 860 200 flow-animation-5step.gif 20 /tmp/frames
python3 tools/build-gif.py 560 150 flow-animation-5step-560.gif 20 /tmp/frames

# 6 番目の引数でキャンバスサイズを固定できる（他の素材と枠を揃えたいとき）。
# 絵は歪ませず、収まるように縮小して白地の中央に置かれる
python3 tools/build-gif.py 600 200 flow-animation-5step-600x408.gif 20 /tmp/frames 600x408
```

5コマ版のパネルは 1431.15 × 1365.98、3コマ版は 2011.62 × 1365.98 で、
**高さが同じ**です。つまり高さを 408px に揃えると絵の縮尺も一致します
（3コマ版は 600×408、5コマ版は 427×408）。

`build-gif.py` はループ全体から色を集めて 1 つのパレットを作るため、
フレーム間で色がちらつきません。

ファイルサイズを抑えるコツ: fps を落とすのが一番効きます。次に効くのは
「止まっている間は動かさない」こと — 常時ゆらぐ要素があると全フレームの
全ピクセルが変化して、GIF のフレーム間圧縮がまったく効きません。
