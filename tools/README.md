# アニメーションと GIF の書き出し

- `flow-animation.html` … 3コマ版（塗布 → 浸透 → 反応）4秒ループ
- `flow-animation-5step.html` … 5コマ版（塗布 → 浸透 → 結合 → 排出 → 整列）8秒ループ

どちらも 1 つの `requestAnimationFrame` タイムラインで動いていて、
`#seek` スライダーで任意の時刻にスクラブできます。GIF はその仕組みを使って
1 フレームずつキャプチャして作ります。

```bash
# 1. フレームを書き出す（Playwright + Chromium）
node tools/capture-frames.js <html> <秒数> [fps] [出力先]
node tools/capture-frames.js flow-animation-5step.html 8 20 /tmp/frames

# 2. GIF にまとめる（Pillow）
python3 tools/build-gif.py <幅> <色数> <出力.gif> [fps] [フレーム置き場]
python3 tools/build-gif.py 860 200 flow-animation-5step.gif 20 /tmp/frames
python3 tools/build-gif.py 560 150 flow-animation-5step-560.gif 20 /tmp/frames
```

`build-gif.py` はループ全体から色を集めて 1 つのパレットを作るため、
フレーム間で色がちらつきません。

ファイルサイズを抑えるコツ: fps を落とすのが一番効きます。次に効くのは
「止まっている間は動かさない」こと — 常時ゆらぐ要素があると全フレームの
全ピクセルが変化して、GIF のフレーム間圧縮がまったく効きません。
