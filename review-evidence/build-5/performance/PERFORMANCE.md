# Browser performance

Headless Google Chrome 158.0.8127.37 on Windows. A loopback static HTTP server served Build 4 from its frozen offline source ZIP and Build 5 from the development checkout. No HTTP compression. Every run used an independent browser context with CDP caching disabled. Three cold navigations per build, route and viewport. The desktop profile used 1440 × 900, native CPU and unshaped loopback. The mobile profile used 390 × 844, DPR 1, touch emulation, fourfold CPU throttling, 100 ms latency, 1.6 Mbps down and 0.75 Mbps up. Other review processes could share this workstation.

## Cold navigation

Medians shown. LCP uses the browser performance observer. CLS uses the maximum five-second layout-shift session with a one-second gap and recent-input exclusion. Observation ended one second after load and font readiness. Transfer includes the navigation and resources the browser finished by that point.

| Width | Page | Build 4 → 5 LCP (s) | Build 4 → 5 CLS | Build 4 → 5 transfer (KiB) |
|---:|---|---:|---:|---:|
| 1440 | index | 0.17 → 0.23 | 0.000 → 0.000 | 801 → 349 |
| 1440 | jenica | 0.15 → 0.39 | 0.000 → 0.000 | 751 → 625 |
| 390 | index | 3.60 → 1.40 | 0.045 → 0.000 | 801 → 385 |
| 390 | jenica | 3.86 → 1.61 | 0.000 → 0.000 | 751 → 250 |

## Assembly rendering

One 3.2 s requestAnimationFrame sample per state and width, in the first load run. Frame intervals are a browser scheduling proxy; they do not measure compositor drops directly.

| Build | Width | State | Median interval (ms) | 95th percentile (ms) | Intervals over 34 ms / total |
|---:|---:|---|---:|---:|---:|
| 4 | 1440 | visible finite assembly | 16.7 | 16.8 | 1 / 179 |
| 4 | 1440 | assembly offscreen | 16.7 | 16.8 | 0 / 192 |
| 4 | 390 | visible finite assembly | 16.7 | 16.8 | 0 / 192 |
| 4 | 390 | assembly offscreen | 16.7 | 16.8 | 0 / 192 |
| 5 | 1440 | visible automatic assembly | 16.7 | 16.8 | 0 / 185 |
| 5 | 1440 | manually paused | 16.7 | 16.8 | 0 / 191 |
| 5 | 1440 | assembly offscreen | 16.7 | 16.8 | 0 / 188 |
| 5 | 390 | visible automatic assembly | 16.7 | 33.3 | 4 / 170 |
| 5 | 390 | manually paused | 16.7 | 17.0 | 1 / 190 |
| 5 | 390 | assembly offscreen | 16.7 | 17.3 | 0 / 188 |

## Equipment record to evidence

Scripted sequence from the overview through engine room and port engine to supporting evidence. Duration includes Playwright-visible control selection and scrolling, without human discovery/reading time. Event Timing shows the largest reported event duration per run where Chromium supplied a qualifying entry.

| Build | Width | Median scripted journey (ms) | Largest recorded event duration (ms) |
|---:|---:|---:|---:|
| 4 | 1440 | 261 | 40 |
| 4 | 390 | 319 | 56 |
| 5 | 1440 | 860 | 48 |
| 5 | 390 | 1084 | 64 |

The 30 s human task target requires timed participant testing. The 200 ms field INP target requires real visitor measurements. These local tests do not certify either. Mobile LCP differences reflect image priority, asset delivery, parsing and host variability together. Full numeric samples and LCP element identities are in the two JSON files. Repeat on real mobile hardware and the intended hosting path before launch.

## Follow-up on mobile frame variability

On the same 390 px / 4× CPU profile, three additional 3.5 s samples after page load used no recording or encoding process from this test harness. The running assembly produced p95 intervals of 16.9, 16.8 and 16.8 ms. The paused comparison measured 16.8 ms in each run. One running sample contained a 216.6 ms outlier. The other two had no interval above 34 ms. The slowdown in the first cold-load series did not repeat consistently. Physical-device testing should cover starting the animation while a page is still loading. Raw samples are in `steady-mobile-frames.json`.

Build 4 baseline: 30a8f72a273587a3ce8b365895d8a980c15d020f. Build 5 reviewed source: d7e59f1eedc5d4344e61794eb86bd7c4fa3767cc.
