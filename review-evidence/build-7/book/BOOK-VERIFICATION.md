# Native JENICA Book verification

**Frozen website** `e465a79252aa91a24ef2cc2bae206cc09f827fc4`  
**Entry in the offline website** `jenica-book/JENICA.html`  
**Implementation basis** Original November 2026 v7 `jenica-book` documents and reader, with Build 6 browser improvements. Each chapter remains an individual native document. One approved image and its supporting record appear separately because their relationship is unresolved.

| Area | Test and result |
| --- | --- |
| Cover and contents | Original cover link opened At a Glance. Next reached all 13 chapters in order. Previous worked in the reverse direction. Original chapter numbers, active position and cover link were retained. |
| Layout | Chrome 158.0.8127.37 on Windows. The cover and 13 chapters each returned HTTP 200 at 320, 390, 768, 820, 1024 and 1440 CSS pixels, 84 checks total. None produced document-level horizontal overflow. Full navigation and reader tasks ran at 1440 and 390 pixels. |
| Equipment and evidence | At both principal widths, the locator opened the equipment chapter, the record provided its documentary source and qualification, and the evidence link reached the explorer. Browser Back returned to the chapter anchor. The exact serial search result linked directly to the port-engine card. |
| Keyboard and local tools | Keyboard chapter selection, slash search, search result selection, mobile drawer, original US/metric control, and links to Marine, explorer and commissioning passed. Gallery inspection supported keyboard entry, previous/next, Escape and focus restoration. Filtering the library for “bulletin” returned working blurred previews. A JavaScript-disabled mobile check verified 13 chapter links and visible record content. |
| Native transitions | Ordinary document navigation preserves browser history and direct fragment access. A 240 ms entrance on each incoming heading and reading position leaves the rail fixed. The offline mobile test measured the incoming animation, then confirmed its absence with reduced motion. No SPA or cross-document browser API is required. |
| Offline | In a Chrome touch-emulated 390 px viewport with networking disabled, the local file cover, chapter navigation, mobile search, exact engine anchor and enlarged candidate image all worked. Repeated with reduced motion. Both runs recorded zero page errors. |
| Release surface | Resolved 361 HTML links and media references, including fragment targets, plus 196 rebuilt search entries. Scanned release markup, attributes, scripts, data index and CSS against known private identifiers. All released image files were checked for EXIF and identifying metadata fields. No failures in the recorded checks. |
| Review recordings | Four browser screencasts show the original cover and chapter change, serial search, gallery enlargement, evidence status and source-library filter at 1440 px desktop and 390 px touch emulation. MP4 exports were each decoded in full. Captures use real browser output with original timing and no inserted slides. |

**Included evidence.** `native-browser-results.json` contains 84 route/layout results and 15 workflow outcomes with zero browser page errors. `native-offline-motion.json` records local-file behavior under both motion preferences. `release-surface-checks.json` contains the file manifest, hash values, search counts and excluded-surface checks. `native-*-recordings.json` provides capture dimensions, timestamps and frame counts by interaction. The PNGs show the cover, chapter navigation, selected machinery photograph and enlarged bulletin preview.

**Limits.** These tests used desktop Chrome and touch emulation. Physical mobile Safari, screen-reader speech output and on-board use were not tested. Each of the thirteen chapters is present. Source-dependent redactions and unavailable originals are itemized in `PUBLICATION-MANIFEST.md`. The Book does not certify equipment condition or current nameplate identity.

