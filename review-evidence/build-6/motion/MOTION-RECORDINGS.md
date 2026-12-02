# Build 6 browser motion recordings

All clips record the actual rendered public website in headless Chrome. CSS viewports were 390 × 844 and 1440 × 900 at DPR 1. The desktop capture was downsampled to a 1008 × 630 bounding box. Silent H.264 encoding uses 12 fps, repeating existing browser frames during holds. Browser frame stability is separately measured in tests/performance/.

| Interaction | Desktop | Mobile |
|---|---|---|
| Two complete ten-second assembly cycles in view. | [1440px · 22.5s](1440-assembly.mp4) | [390px · 22.5s](390-assembly.mp4) |
| Manual pause and resume, offscreen suspension and visible return. | [1440px · 6.4s](1440-playback.mp4) | [390px · 6.4s](390-playback.mp4) |
| Reduced-motion presentation. The five source categories and original cover stay available. | [1440px · 2.5s](1440-reduced-motion.mp4) | [390px · 2.1s](390-reduced-motion.mp4) |
| Photography, product entry and natural movement between Marine sections. | [1440px · 13.0s](1440-editorial.mp4) | [390px · 12.9s](390-editorial.mp4) |
| Vessel overview → engine room → port engine → technical record → evidence and return. | [1440px · 5.3s](1440-equipment-evidence.mp4) | [390px · 5.3s](390-equipment-evidence.mp4) |
| Guided questions, supporting evidence and return to selected question. | [1440px · 4.4s](1440-ask-jenica.mp4) | [390px · 4.3s](390-ask-jenica.mp4) |

## Observed playback

- 390px. Automatic iteration events at [10, 20] seconds. The timeline froze on manual pause and while offscreen. Visible return resumed the timeline. Reduced-motion preference returned zero active cover animations.
- 1440px. Automatic iteration events at [10, 20] seconds. The timeline froze on manual pause and while offscreen. Visible return resumed the timeline. Reduced-motion preference returned zero active cover animations.
