# The World in One Page — Wednesday, 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b73-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b73-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image summing up world news on **Wednesday, 25 November 2026** — 50 stories
on a single front page (1024×1024).

## Top stories

1. **Trump slaps new tariffs on 14 trade partners** — China 20%, EU 15%,
   Vietnam 20%; USTR announced the plan after an 8-month Section 301 probe.
2. **Kospi crashes 6.16% in chip-stock rout** — Samsung −9.9%, SK Hynix −11.1%,
   circuit breaker tripped, foreign investors sold a net KRW 1.95tn.
3. **First foreign astronaut boards Tiangong** — Pakistan's Muhammad Zeeshan
   Ali, 40, flew aboard Shenzhou-24, China's 18th crewed spaceflight.

Plus a map of 13 places where the news happened (Washington, Seoul,
Jiuquan, Taipei, Tokyo, Gaza, Cairo, Cartagena, New York, Madrid, Bogor,
Iowa, Honiara), a six-cell numbers strip, 37 more stories, and a DATE CHECK
separating 25 Nov stories from 24/23 Nov items that were left out.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` (1024×1024, ≤1 MiB).
  Run it with `python3 gen.py`.
- `main.py` (standard library only) copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png`, so the graded run needs no image library.

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.

## License

MIT — see [LICENSE](LICENSE).
