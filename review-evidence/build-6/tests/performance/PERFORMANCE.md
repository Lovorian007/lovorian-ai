# Loading, rendering and input measurements

Headless Chrome 158.0.8127.37 on Windows with a loopback static HTTP server. Twelve cold runs for each build, split across two routes and two widths. Each row uses the median of three fresh browser contexts with cache disabled. Build 5 was served from its verified source ZIP. Build 6 used the source identified in the review.

Desktop used 1440 × 900, native CPU and unshaped loopback. Mobile used 390 × 844, DPR 1, touch emulation, fourfold CPU throttling, 100 ms latency, 1.6 Mbps down and 0.75 Mbps up. Measurements ended one second after load and font readiness. The static server applied no HTTP compression.

| Viewport and route | Build 5 → 6 LCP (s) | Build 5 → 6 CLS | Build 5 → 6 transfer (KiB) |
|---|---:|---:|---:|
| 390px / index | 1.27 → 1.72 | 0.000 → 0.000 | 384 → 399 |
| 390px / jenica | 1.53 → 1.52 | 0.000 → 0.000 | 249 → 297 |
| 1440px / index | 0.18 → 0.24 | 0.000 → 0.015 | 349 → 560 |
| 1440px / jenica | 0.12 → 0.16 | 0.000 → 0.000 | 383 → 397 |

## Assembly frame intervals

Single 3.2-second requestAnimationFrame sample for each state and width. Sampling measures browser scheduling intervals. It cannot identify all compositor drops. The test workstation was shared.

| Build | Width | State | Median (ms) | p95 (ms) | Over 34 ms / total | Worst (ms) |
|---:|---:|---|---:|---:|---:|---:|
| 5 | 1440 | visible automatic assembly | 16.7 | 16.9 | 0/184 | 33.5 |
| 5 | 1440 | assembly offscreen | 16.7 | 16.8 | 0/192 | 17 |
| 5 | 390 | visible automatic assembly | 16.7 | 16.8 | 0/192 | 16.8 |
| 5 | 390 | assembly offscreen | 16.7 | 16.8 | 0/192 | 16.9 |
| 6 | 1440 | visible automatic assembly | 16.7 | 16.8 | 0/190 | 25 |
| 6 | 1440 | manually paused | 16.7 | 16.9 | 0/191 | 33.5 |
| 6 | 1440 | assembly offscreen | 16.7 | 16.9 | 0/191 | 24.9 |
| 6 | 390 | visible automatic assembly | 16.7 | 16.8 | 0/192 | 16.9 |
| 6 | 390 | manually paused | 16.7 | 16.9 | 0/192 | 17 |
| 6 | 390 | assembly offscreen | 16.7 | 16.9 | 0/192 | 17.1 |

## Evidence journey and input

The scripted engine room → port engine → supporting evidence path includes browser scrolling and control activation. The values do not measure human reading or discovery. The Event Timing maximum is synthetic and cannot establish field INP.

| Build | Width | Median scripted time (s) | Longest reported event duration (ms) |
|---:|---:|---:|---:|
| 5 | 390 | 0.78 | 64 |
| 5 | 1440 | 0.84 | 32 |
| 6 | 390 | 0.93 | 104 |
| 6 | 1440 | 0.77 | 56 |

Obtain human task timing, physical-device results and field INP before evaluating launch targets. LCP and CLS here describe synthetic cold loads only.

## Public Book entry and reader

Build 6 introduced both routes. Three additional cold runs per width and route used the same lab conditions.

| Width | Route | Median LCP (s) | Median CLS | Transfer (KiB) |
|---:|---|---:|---:|---:|
| 390 | book | 1.48 | 0.000 | 256 |
| 390 | book-reference | 1.28 | 0.000 | 361 |
| 1440 | book | 0.11 | 0.000 | 366 |
| 1440 | book-reference | 0.17 | 0.016 | 361 |

The full-bleed photographic homepage increased desktop median transfer by 211 KiB. Mobile homepage LCP rose by 0.45 s against the freshly rerun Build 5 baseline; desktop homepage CLS rose to 0.015. These samples remain within the stated 2.5 s LCP and 0.1 CLS lab targets. Repeat under physical-device conditions and production delivery before launch.
