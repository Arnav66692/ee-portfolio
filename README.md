# EE portfolio

Arnav Singh builds chips and tools that check an AI model before it ships. This repo holds the status board for that work: what is built, what each project measured, what is still open, and what comes next.

**Live board:** https://claude.ai/artifact/96cvKcLyFi42BZbzJEMSvE

![MAC8 routed layout on SkyWater 130 nm](docs/img/die.webp)

The image is the routed MAC8 layout, the first chip in the portfolio. The board hides it under a contour map that the cursor wipes away.

## What is built

Every number below comes from a result file in the project folders, as of December 5, 2026.

| Project | What it does | Result | Status |
| --- | --- | --- | --- |
| MAC8 | An int8 multiply-add block, taken from RTL to a finished Sky130 layout | Layout closed | Done |
| MAC8 Release | An $80 iCEBreaker FPGA scores a new model on labeled data and lets it take over only if it is better | 240 of 240 frames matched in the software dry run, 10,728 UART bytes matched | Software done, waits on a board |
| Model to chip | Turns a small trained classifier into a checked chip layout with a receipt | 1,929 of 1,929 DigitNet frames correct, 19 of 19 Tiny Tapeout prechecks | Built, receipt says not submission ready |
| Packed engine | A fixed-weight math engine racing Ankhdjet's Darga chip | 77 cycles per query against 396, 5.14x fewer | Routed, 38 slew violations left |
| Release gate | Checks a new model on a vLLM server before real users see it | Works on a Mac | Built, needs one real GPU |
| Near-memory MoE | Keeps expert weights near the math to cut traffic on a Granite model | 20.86x less socket traffic cold, 26.06x warm, on 4 prompts | Pilot, too few prompts to trust |

## The main bet

A model burned into silicon is fast and cheap, then goes stale when a better version ships. The plan keeps the stable weights of Bonsai 2.5 27B in mask ROM and adds a writable patch bank of at most 10% of the weight bytes. Upgrades install as signed patches that the chip checks block by block, switches between queries, and rolls back if they fail.

What is shown so far:

- One real Bonsai 27B layer, 89,128,960 weights, replayed on a Mac. 417,792 outputs match MLX, worst error 0.00047.
- The patch bank RTL simulates activate, reject and roll back.
- Checking an update reads 149.9x fewer bytes than a full scan.
- A 61,653-byte patch on the frozen 27B model took Banking77 from 201 to 217 of 240 and moved ARC by 2 of 200.

What is still open, reported as measured:

- A second upgrade did nothing, 48 of 56 before and after.
- The December 5 slot pilot missed its pass bar. A full tune of the last layer gained 7 of 240 against a bar of 12.
- The overlay costs 31.94% and 27.86% area at synthesis. The target is 10%.
- There is no die yet. The real proof is two useful upgrades on one returned chip at 2x lower energy per task than a GPU.

ROMA, BitROM, TOM and Taalas already pair a ROM base with LoRA updates, so the frozen base is not new. Two useful upgrades on one fixed chip with a measured energy win has not been shown.

## Repo layout

```
docs/index.html           the status board, one HTML file with inline CSS and JS
docs/img/die.webp         MAC8 layout render used in the hero
scripts/build_single.py   inlines the image into one self-contained HTML file
```

The page has no build step and no dependencies. It loads Mona Sans and Gloock from Google Fonts.

## Run it locally

```bash
python3 -m http.server 8000 --directory docs
```

Then open http://localhost:8000.

## Build the single-file version

The live board is one HTML file with the image inlined. To rebuild it:

```bash
python3 scripts/build_single.py
```

This writes `build/index-single.html`, about 370 KB.

## Host it on GitHub Pages

Once the repo is public, open Settings, then Pages, and set the source to the `main` branch and the `/docs` folder. The board will then be served at `https://arnav66692.github.io/ee-portfolio/`.

## How the work was done

Agents wrote most of the code. Arnav set the goals, the checks and the pass bars, and every claim on the board points to a result file.

## License

Apache 2.0, see [LICENSE](LICENSE).
