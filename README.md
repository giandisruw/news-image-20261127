# THE WORLD — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/giandisruw/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/giandisruw/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Built for the [make.fun](https://make.fun/bounty/news-image-20261127) bounty
`news-image-20261127` — "Sum up 27 November's world news in one image".

## The image

A one-page newspaper front page for Friday 27 November 2026,
drawn by a Python program (Pillow, build time only).

The front page leads with the drone strike in Kuwait: drones hit
a Kuwaiti air-defence site on Thursday, killing two Italian
technicians and wounding two more. Italy and Kuwait blame Iran;
Tehran denies any role and offers a joint inquiry. The lead
illustration shows a drone crossing the night sky over the Gulf
as fire burns at a coastal facility, with the Kuwait Towers on
the far shore.

Below it, six more stories from the day:

- **New York** — a Thanksgiving nor'easter lashed the US East
  Coast, cutting power to about 900,000 people; the 100th Macy's
  parade was postponed for the first time ever, to Saturday.
- **Bangkok** — an explosion at Bangchak's Phra Khanong refinery
  injured nine people; all production units were shut down.
- **Gaza** — Hamas was weighing its response after Israeli strikes
  killed 10 people in Gaza, Reuters reported on Friday.
- **Pyongyang** — North Korea's Kim Jong Un vowed to build more
  nuclear weapons after ignoring an overture from President Trump.
- **Space** — the FCC authorised SpaceX's Starmind plan: up to a
  million orbital data-centre satellites, first launch by 2033.
- **London** — net migration to Britain fell to its lowest level
  since 1997, excluding the pandemic years.

A dark ticker at the foot carries US growth revised up to 4.3%,
the start of Black Friday sales, the Gukesh–Sindarov draw in
Game 3 of the World Chess Championship, and Jannik Sinner out of
the Australian Open with a knee injury.

## How it works

`build_image.py` renders the front page to `entry.png`
(1024×1024 PNG, well under the 1 MiB limit) with all text wrapped
to its column, so nothing overlaps or is cut off. The lead
illustration is drawn on a panel of its own, so the sea, the blast
and the smoke are clipped to the panel and cannot spill onto the
caption or the stories below. No network, no clock, no randomness
at render time (the star field uses a fixed seed).

`main.py` is the entrypoint: standard library only, it checks the
bundled `entry.png` is a real PNG under the 1 MiB limit and copies
it to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`),
printing its sha256. Running it twice writes byte-identical output.

To re-render the image locally:

```sh
python3 build_image.py
```

To test the entrypoint:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The rendered image was checked visually: every headline and
caption is legible, nothing overlaps, and the page fits its
1024×1024 frame.

## Files

- `main.py` — entrypoint: copies the bundled `entry.png` to the output directory (stdlib only)
- `build_image.py` — the drawing code and all story text (Pillow, build time only)
- `entry.png` — the rendered front page
- `NOTES.md` — research notes: every story with its sources
- `README.md` — this file
- `LICENSE` — MIT licence
- `.makefun/owner.json` — claim file naming the payout wallet
