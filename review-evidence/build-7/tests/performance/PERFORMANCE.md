# Loading and motion measurements

Reviewed revision e465a79252aa91a24ef2cc2bae206cc09f827fc4. Windows, headless Google Chrome 158.0.8127.37, device pixel ratio 1. The frozen website files were served from a private loopback HTTP server. Contacts, intake and payment tests blocked external navigation and form POSTs.

Each page/width uses the median of three cold contexts with cache disabled. Mobile used 390 × 844 CSS pixels, DPR 1, touch emulation, 4× CPU throttling, 100 ms network latency, 1.6 Mbps download and 0.75 Mbps upload. Desktop used 1440 × 900 and unshaped loopback. Runs ended one second after load and local font readiness. The server did not compress responses. The script used PerformanceObserver LCP and CLS session windows.

| Build | Viewport | Route | LCP (s) | CLS | Transfer (KiB) |
|---|---:|---|---:|---:|---:|
| 6 | 390 | index | 1.74 | 0.000 | 398 |
| 6 | 390 | jenica | 1.55 | 0.000 | 297 |
| 6 | 1440 | index | 0.24 | 0.000 | 559 |
| 6 | 1440 | jenica | 0.13 | 0.000 | 396 |
| 7 | 390 | index | 1.55 | 0.000 | 406 |
| 7 | 390 | jenica | 1.55 | 0.000 | 300 |
| 7 | 1440 | index | 0.24 | 0.000 | 568 |
| 7 | 1440 | jenica | 0.16 | 0.000 | 399 |
| 7 | 390 | jenica-book/JENICA | 0.97 | 0.000 | 270 |
| 7 | 390 | jenica-book/book/gallery | 2.40 | 0.000 | 700 |
| 7 | 390 | jenica-book/book/propulsion | 1.45 | 0.000 | 215 |
| 7 | 390 | pre-survey-report | 1.28 | 0.000 | 253 |
| 7 | 1440 | jenica-book/JENICA | 0.15 | 0.002 | 431 |
| 7 | 1440 | jenica-book/book/gallery | 0.20 | 0.001 | 700 |
| 7 | 1440 | jenica-book/book/propulsion | 0.16 | 0.000 | 215 |
| 7 | 1440 | pre-survey-report | 0.12 | 0.000 | 253 |

Desktop homepage CLS across the three cold runs was 0.109, 0.000, 0.000. One run exceeded 0.10. Investigate the intermittent first-view layout shift on a physical device before release.

## Animation sampling

Short requestAnimationFrame samples capture browser scheduling, not every compositor frame. Each row is one sample on the shared workstation.

| Width | Interaction | Median frame interval (ms) | p95 (ms) | Worst (ms) | Intervals >34 ms |
|---:|---|---:|---:|---:|---:|
| 1440 | visible automatic assembly | 16.7 | 16.9 | 25.1 | 0/191 |
| 1440 | manually paused | 16.7 | 17 | 25.1 | 0/190 |
| 1440 | assembly offscreen | 16.7 | 16.8 | 25.1 | 0/192 |
| 390 | visible automatic assembly | 16.7 | 16.9 | 33.3 | 0/189 |
| 390 | manually paused | 16.7 | 16.8 | 25.1 | 0/190 |
| 390 | assembly offscreen | 16.7 | 16.8 | 33.5 | 0/191 |
| 390 | Ask JENICA exchange | 16.7 | 33.1 | 100.1 | 5/197 |
| 390 | Exterior leader activation | 16.7 | 17.1 | 100.1 | 2/141 |
| 390 | Equipment and source selection | 16.7 | 33.5 | 267.1 | 5/132 |
| 390 | Photographic evidence dialog | 16.7 | 17 | 133.7 | 1/99 |
| 390 | Native scrolling through dated entries | 16.6 | 16.9 | 33.5 | 0/146 |
| 1440 | Ask JENICA exchange | 16.7 | 17 | 17.7 | 0/213 |
| 1440 | Exterior leader activation | 16.7 | 17 | 149.8 | 2/123 |
| 1440 | Equipment and source selection | 16.7 | 17 | 65.8 | 1/145 |
| 1440 | Photographic evidence dialog | 16.7 | 16.9 | 17.1 | 0/93 |
| 1440 | Native scrolling through dated entries | 16.7 | 17 | 17.1 | 0/139 |

## Input and task limits

The scripted equipment journey includes play-control interaction and browser scrolling. It does not include a human finding, reading or understanding the evidence. Device-specific performance and field INP remain unverified.

| Width | Median scripted equipment time (s) | Largest synthetic input event (ms) |
|---:|---:|---:|
| 390 | 1.08 | 152 |
| 1440 | 0.79 | 128 |
