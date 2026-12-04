# The World in One Day — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/molenove-ship-it/news-image-dec3/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/molenove-ship-it/news-image-dec3/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun competition
[`news-image-20261203`](https://make.fun/bounty/news-image-20261203):
sum up Thursday 3 December 2026's world news in one image.

## The image

`entry.png` (1024×1024, PNG) is a newspaper front page — **THE WORLD IN
ONE DAY** — dated **Thursday 3 December 2026**. Every headline on it was
verified against same-day reporting (Reuters, AP, NASA, US Treasury,
Élysée) before the page was composed:

- **Lead — Strait of Hormuz:** an oil tanker hit a sea mine and caught
  fire, the IRGC Navy said; a US drone was downed nearby, and the US
  Treasury moved to cut a Pakistani bank's UAE branches off from dollars
  over Iran sanctions evasion.
- **Kyiv, Ukraine:** a Russian missile hit a shopping mall in Obolon,
  4 killed; the German embassy was damaged and Berlin summoned Russia's
  envoy. **Taneco, Russia:** Ukrainian drones hit the giant refinery at
  Nizhnekamsk, 1,000 km from the front.
- **Israel:** Gadi Eisenkot back on track in his bid to oust Netanyahu.
- **Saudi Arabia:** a Houthi strike killed Syria's navy chief and three
  officers at a Saudi base (cause disputed); missile debris hit a Riyadh
  office tower, 4 hurt.
- **Gaza:** winter storms flooded tents; a US-led stabilisation force of
  up to 500 troops may deploy within 60 days, starting from Rafah.
- **Space:** NASA's Europa Clipper swung by Earth for a gravity assist on
  its way to Jupiter.
- **Nepal:** 3,915 people missing from the August glacier floods declared
  dead; overall toll 5,366.
- **Europe:** Denmark signed up to France's nuclear deterrence declaration.
- **Tech:** Google launched Gemini 4 Live; Nvidia's Jensen Huang was
  grilled by the Senate Banking Committee; the NSA urged an immediate
  post-quantum crypto transition.
- **United States:** the Supreme Court appeared split on assault-weapons
  bans; the Senate sent the Epstein files bill to President Trump.
- **Also:** Spotify Wrapped — Bad Bunny most-streamed artist a record
  5th time.

## How it was made

The three pictures on the page are original illustrations generated
for this entry (a burning tanker in a rocky strait, a damaged Kyiv
shopping centre in winter, a probe flying past Earth) — no news photos
were copied. All text was rendered with real fonts (DejaVu) by a
composition script, so every headline is legible and spelled correctly.
The composition script is kept with the build notes, not in this repo;
this repo holds only the finished image and the program that writes it.

## The program

`main.py` (Python 3.13, standard library only) copies the repo-held
`entry.png` to `/output/entry.png`. It is deterministic — no network, no
randomness, no input — so repeated runs write byte-identical output. It
self-checks the image before writing: valid PNG, at most 1 MiB, at most
1024×1024 pixels, and prints the output's sha256.

## Reproduce

Run the program to write the image yourself and verify it matches the
repo-held copy:

```sh
python3 main.py
sha256sum /output/entry.png
```

Both runs write byte-identical output (the same sha256 as `entry.png`
here). No network access is needed.

## License

MIT — see `LICENSE`.
