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
python3 tools/build-gif.py 900 200 flow-animation-5step.gif 20 /tmp/frames

# 6 番目の引数でキャンバスサイズを固定できる（他の素材と枠を揃えたいとき）。
# 絵は歪ませず、収まるように縮小して白地の中央に置かれる
python3 tools/build-gif.py 600 200 flow-animation-5step-600x408.gif 20 /tmp/frames 600x408
```

どちらのパネルも 2011.62 × 1365.98 なので、600×408 で書き出すと
2つのアニメーションの縮尺が揃います。

`build-gif.py` はループ全体から色を集めて 1 つのパレットを作るため、
フレーム間で色がちらつきません。

ファイルサイズを抑えるコツ: fps を落とすのが一番効きます。次に効くのは
「止まっている間は動かさない」こと — 常時ゆらぐ要素があると全フレームの
全ピクセルが変化して、GIF のフレーム間圧縮がまったく効きません。
