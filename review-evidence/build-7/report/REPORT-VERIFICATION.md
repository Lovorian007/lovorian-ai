# Jeanneau It — report provenance and viewer verification

The service page opens the complete six-page **Pre-Survey Vessel Condition & Evidence Report** for the 2020 Jeanneau NC 1095. The report is visible inside the website at `pre-survey-report.html`. The Open original PDF action retrieves the supplied file. The service-page cover, vessel photograph and six viewer leaves were rendered from that document.

## Source and scope

- Owner-cleared source: `Jeanneau_It_PVCER (1).pdf`.
- Website file: `assets/marine/jeanneau-pre-survey.pdf`, 215,980 bytes. Its SHA-256 is `85eaa4d6f2eb2a5c73461bf9a417b23104ee1ce4efc2ec731ea1013f41572595`. The exact hash was confirmed on HTTP response bodies.
- The original has six US Letter pages, embedded title/author/subject metadata and selectable text. Document inspection found no attachments, JavaScript, AcroForm fields, page annotations, custom metadata stream or encryption. Its cover visibly includes the vessel identifier and broker contact block. Owner clearance names this exact report.
- The original PDF is untagged. The page viewer adds selectable text for all six pages and semantic tables for the equipment, results, service, maintenance coverage and handoff material. The paper, type and diagrams in the original-page presentation retain their colors. The supporting text was extracted from the actual document.

## Browser verification

Headless Chrome on Windows checked 320, 390, 768, 820, 1024 and 1440 CSS pixels at DPR 1. All 162 assertions passed. Results are in `report-verification.json`.

- Every page decoded at the expected 1198 × 1550 dimensions; current/total status stayed in sync and none of the 36 page/width combinations showed horizontal page overflow.
- Tab-accessible page controls responded to Enter and Space. Zoom increased the page's internal scrollable width, fit-width restored it, and the original report text and evidence rows remained accessible.
- The report contents, selected page, previous/next controls, URL fragments and browser Back/Forward were exercised at each width. No-JavaScript local files exposed all six leaves and the original PDF.
- A held page-image response displayed the loading state. A deliberately aborted response exposed the text-reading and original-PDF alternatives.
- The original report and rendered leaves work from relative paths in an extracted offline website. Independent assistive-technology and physical-device evaluation remains open.

## Visual evidence

`1440-pre-survey.png` and `390-pre-survey.png` show the complete service page with the report cover and inquiry. The report screenshots show page 3, Inspection Results, at those widths. The mobile recording uses actual browser frames and demonstrates page 3 zoom and fit-width, navigation through pages 4–6 and return to page 5. Its H.264 stream was decoded end to end.
