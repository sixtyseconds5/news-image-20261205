# The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sixtyseconds5/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sixtyseconds5/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 newspaper front page that sums up the world news of
Saturday, 5 December 2026 — masthead, lead story, and eight supporting
stories, with every illustration drawn in code. Built for make.fun's
"Sum up 5 December's world news in one image" bounty ($100 in USDC).

## How to run

```bash
python3 gen_poster.py   # draws entry.png (1024x1024 PNG)
python3 main.py         # copies entry.png to /output/entry.png,
                        # verifying SHA-256 of source vs copy
```

`main.py` uses only the Python standard library. Set
`MAKEFUN_OUTPUT_DIR` to choose a different output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Requirements: Python 3 and Pillow (`pip install Pillow`) for
`gen_poster.py` only.

## The stories

Every fact below comes from real reporting published on 4–5 December
2026. Sources are credited on the poster itself.

1. **Lead — F-16 down in the Strait of Hormuz; pilot rescued by drone boat.**
   A U.S. F-16 went down near the Strait of Hormuz on Friday 4 December.
   The pilot ejected and was first pulled from the water by an unmanned
   U.S. Navy drone boat, then by an Air Force rescue team. The Pentagon
   treats the loss as a likely shootdown by Iranian missiles; the cause is
   not yet confirmed. Days earlier, Iran said three oil tankers struck
   naval mines in the strait. — *CNN / AP / Washington Post*
2. **Blast kills five at Russian nuclear centre.** An explosion at the
   VNIIEF research centre in Sarov killed five staff. Officials said
   radiation levels were normal and blamed the self-detonation of a powder
   charge. — *BBC / AP / Reuters*
3. **Nvidia chief grilled over chips "smuggled to China".** Jensen Huang
   faced a bruising U.S. Senate hearing; he said he did not know or could
   not recall more than 200 times in a private interview. Nvidia shares
   slid. — *BBC / AP*
4. **At least 62 killed in Papua riots.** Riots in Indonesia's Papua
   region killed at least 62 people and injured 69, police said, after
   rumours spread that Papuan students had been killed in Sulawesi. Over
   11,000 residents were evacuated. — *Reuters / AP*
5. **Trump pardons Billie Holiday, 80 years on.** President Trump
   posthumously pardoned jazz legend Billie Holiday, nearly 80 years after
   her narcotics conviction — one of 63 pardons and commutations signed on
   Thursday. — *BBC / AP*
6. **U.S. jobs fall by 6,000 in November.** American employers cut 6,000
   jobs, far below the 90,000 gain economists expected, though unemployment
   dipped to 4%. — *BBC / Reuters*
7. **Bitcoin sinks to a two-year low.** Bitcoin tumbled to its lowest in
   two years as fears grew that artificial intelligence could break
   today's encryption. — *BBC / AP*
8. **Bolton jailed for six months.** Former national security adviser John
   Bolton was sentenced to six months in prison after pleading guilty in a
   classified-documents case. — *AP*
9. **World's largest wildlife crossing opens.** The Wallis Annenberg
   Wildlife Crossing opened over ten lanes of Highway 101 near Los
   Angeles — 1,250 feet of bridge, 13 acres, $114m — giving mountain lions
   a safe way across. — *BBC / AP*

## Notes

- The poster is drawn entirely with Pillow primitives (rectangles,
  polygons, arcs, text). No photographs or downloaded images are used.
- `gen_poster.py` is the generator; `main.py` is the entry point that
  delivers `entry.png` byte-for-byte with a SHA-256 check.
- All figures (tolls, job numbers, dates) are taken from the cited
  reporting; where a cause was still unconfirmed at press time (the F-16),
  the poster says so.
