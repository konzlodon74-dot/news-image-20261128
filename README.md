# World News in One Image — Saturday 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128) [![rank](https://make.fun/badge/news-image-20261128/konzlodon74-dot/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128) [![reward](https://make.fun/badge/news-image-20261128/konzlodon74-dot/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128): "Sum up 28 November's world news in one image."

## The image

`entry.png` (1024×1024) summarizes **35 verified stories from Saturday 28 November 2026** using the winner template:

- 13 illustrated cards for the day's top stories, each with a big specific number/fact, a short headline, a named source (Reuters, BBC, AP, USGS, …), a trust tag (OFFICIAL / CONFIRMED / REPORTED), a region label and a simple drawn icon.
- A world map with numbered pins matching the 13 cards, plus region chips.
- A "day in numbers" strip (10/110 Afghan blast toll, 1,246 drones claimed downed, M6.7 Kamchatka quake, 18–3 Falklands tribunal vote, 7M+ Taiwan referendum YES votes, $91 Brent, 44,500 marching in France, 16 UN hunger hotspots).
- An "ALSO ON SATURDAY" briefs list with 22 further verified stories.
- A UTC timeline strip of key Saturday events.
- A DATE CHECK footer naming notable 26/27 November stories deliberately excluded (Germany's €556B budget vote, France's recession data, New Zealand's final count, the Kuwait drone deaths, and more).

Every story happened or was first reported on 28 November 2026 in some time zone; sources are printed on the image itself.

## Files

- `main.py` — stdlib-only entrypoint; copies `entry.png` from its own directory into `$MAKEFUN_OUTPUT_DIR` (fallback `/output`). Idempotent: repeated runs write identical bytes.
- `entry.png` — the submitted 1024×1024 image (≤ 1 MiB).
- `compose_image_28.py` — the PIL script that draws `entry.png` from the researched story set.
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).
