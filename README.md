# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/PradiptaAli/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/PradiptaAli/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for make.fun bounty [news-image-20261206](https://make.fun/bounty/news-image-20261206).

Sunday 6 December 2026, in one 1024x1024 PNG front page:
33 dated stories, 11 regions, date-checked.

Lead stories: the IRGC claim that 5 tankers exploded east of
Hormuz, Eisenkot's midnight deadline to form an Israeli government
(48/61 seats), Gambia counting marble votes, and the Azores floods
on Sao Miguel. Also covered: the F1 Abu Dhabi finale (Hadjar on
pole, 58 laps), Wall Street opening for 23 hours, the North Cyprus
election (227,642 voters), the Amami quake, chess, Australia's heat,
the Doha Forum, and 21 more stories numbered 13-33.

The page has a Sunday-in-UTC strip, a day-in-numbers row, a
schematic world map with numbered pins, and a DATE CHECK box that
explicitly leaves out stories from other days: the Fort Hood
execution (Sat 5 Dec), the Reko Diq mine attack (Sat 5 Dec), the
Fujian tunnel fire (Fri 4 Dec), the US F-16 down (Fri 4 Dec), and
the Alaska M7.4 quake (Sat 5 Dec). Each story is tagged CONFIRMED,
REPORTED, CLAIM, or SCHEDULED, with sources listed at the foot.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies
the bundled `image.png` to `/output/entry.png`. Running it twice
produces the same bytes.

`image.png` was drawn with Pillow by the build script
`generate_image_v2.py` (kept outside the submitted repo history in
the working folder, the image itself is the entry asset).

## License

MIT, see LICENSE.
