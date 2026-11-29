# Saturday 28 November 2026 — World News in One Image

Final full-day entry for the make.fun bounty
[news-image-20261128](https://make.fun/bounty/news-image-20261128).

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128) [![rank](https://make.fun/badge/news-image-20261128/konzlodon74-dot/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128) [![reward](https://make.fun/badge/news-image-20261128/konzlodon74-dot/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Bounty page: https://make.fun/c/news-image-20261128

## What it is

One 1024×1024 PNG summing up Saturday 28 November 2026: 32 dated stories
(13 illustrated cards with big numbers, sources and OFFICIAL / CONFIRMED /
REPORTED trust tags, plus 19 compact briefs), a UTC timeline strip, a
"day in numbers" strip, a world map with numbered pins, and a DATE CHECK
footer listing other-day stories deliberately excluded.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (stdlib only) copies the bundled `entry.png` to the output
directory. `compose_image.py` regenerates the image with Pillow.

## License

MIT — see [LICENSE](LICENSE).
