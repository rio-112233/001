# makefun-news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/rio-112233/001/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/rio-112233/001/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# Sum up 6 December's world news in one image

Entry for the make.fun bounty
[“Sum up 6 December's world news in one image”](https://make.fun/bounty/news-image-20261206).

## What it is

A single 1024×1024 PNG front page — “The World in One Image, 6 December 2026” —
that sums up the day's world news as a picture editor would: one lead story,
four more stories, and a space / politics / markets ticker at the foot.

## Stories in the image

1. **Gaza (lead)** — Israel says it has killed Nafez Sabih, chief of
   Hamas's Al-Qassam Brigades in Gaza, in an overnight strike; a hospital
   source reports at least four dead in a strike on a residential
   building in Gaza City.
2. **Pakistan** — Eight hostages killed in the attack on the Reko Diq
   copper-gold mine in Balochistan: one Australian, two South Africans
   and five Pakistanis. Pakistan says all the attackers are dead.
3. **United States** — The US Army executes Fort Hood gunman Nidal
   Hasan by firing squad in Texas, the first US military execution
   since 1961; his appeals, including to the Supreme Court, failed.
4. **Ukraine** — Russian drone and missile attacks kill 12 across
   Ukraine; the Kaniv hydroelectric dam on the Dnieper is a main
   target. CIA chief John Ratcliffe says Putin is unlikely to seek a
   peace deal before spring.
5. **Strait of Hormuz** — Iran's Revolutionary Guards claim five
   tankers caught fire in the Strait; an Indian tanker with 33 sailors
   aboard was hit by a projectile off the Emirates, with no casualties.
6. **Ticker** — US Admiral Paparo calls China's first space-fired
   weapon test "brazen"; Gambia votes, with President Barrow seeking a
   third term; markets: Nasdaq −2.4%, Nikkei −2.7%, Brent $91.63.

Sources: Horizon (6 December 2026 daily brief, multiple sources per
story); Reuters via The Defense News / TBS News (China Shiyan-33
space weapon test, Admiral Paparo, 5–6 December 2026); The Guardian
(CIA chief Ratcliffe on Ukraine, 6 December 2026); market closes for
Friday 5 December 2026 as reported 6 December 2026.

## How it works

`main.py` is deliberately simple and deterministic: it copies the
bundled `image.png` to `/output/entry.png` (creating `/output` if
needed). No network access, no randomness — repeated runs write
identical bytes. The image itself was drawn programmatically
(Python/Pillow, DejaVu Sans) so every headline is crisp and readable,
with no AI-generated garbled text.

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024 PNG, < 1 MiB)
```

## Licence

MIT — see `LICENSE`.
