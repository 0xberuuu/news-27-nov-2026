# The World Today — Friday 27 November 2026

![badge](https://make.fun/badge/news-image-20261127.svg)
![rank](https://make.fun/badge/news-image-20261127/0xberuuu/news-27-nov-2026/rank.svg)
![reward](https://make.fun/badge/news-image-20261127/0xberuuu/news-27-nov-2026/reward.svg)

One image summing up the world news of Friday 27 November 2026, drawn as a
newspaper front page. The hero story is the EU summit ending with no deal on
Ukraine aid (€45bn loan and the 2028–2034 budget undecided), alongside six
more stories from the day: Kuwait summoning Iran's envoy after the deadly
drone strike, Thanksgiving storms cutting power to 800,000+ US homes, Ebola
cases passing 12,000 in Congo, the UN warning of 16 hunger hotspots, Spain
voting on Sunday, and China stocks jumping 3.7%.

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This copies `entry.png` to `out/entry.png`. The image is 1024×1024 PNG,
under 1 MiB, and every run writes the same bytes.

## How the image was made

`draw.py` draws the front page from scratch with Pillow (masthead, hero
illustration, and six small story illustrations). No photographs or outside
artwork are used.
