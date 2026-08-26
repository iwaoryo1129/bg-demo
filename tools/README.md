# GIF の書き出し

`flow-animation.html` を 4 秒ループ 25fps で GIF にするための手順です。

```bash
# 1. フレームを /tmp/frames に書き出す（Playwright + Chromium）
node tools/capture-frames.js

# 2. GIF にまとめる（Pillow）
python3 tools/build-gif.py 900 200 flow-animation.gif      # 900px / 200色
python3 tools/build-gif.py 600 160 flow-animation-600.gif  # 軽量版
```

`build-gif.py` はループ全体から色を集めて 1 つのパレットを作るため、
フレーム間で色がちらつきません。
