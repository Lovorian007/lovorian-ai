# Browser and product regression verification

Reviewed website \`e465a79252aa91a24ef2cc2bae206cc09f827fc4\`. Windows, headless Google Chrome 158.0.8127.37, device pixel ratio 1. The frozen website files were served from a private loopback HTTP server. Contacts, intake and payment tests blocked external navigation and form POSTs.

## Responsive and keyboard coverage

- 96 nonredirecting website page/width combinations, at 320, 390, 768, 820, 1024 and 1440 CSS pixels. 0 had horizontal overflow. The native Book hierarchy has its own separate chapter tests.
- 608 checks of the business pages, the guided console and JENICA. 0 failed. 0 unexpected browser/test errors.
- 163 internal link/destination combinations; 0 unresolved. The native Book cover and both legacy entry routes were also exercised in the browser.
- 30 direct entry, legacy chapter bookmark, dated source link, technical leader and photo-dialog checks at 390px and 1440px. 0 failed.
- 166 sampled opaque solid foreground/background text combinations. 0 measured below the applicable WCAG text contrast threshold. Gradients, photos, translucency, logo rendering and AT announcements need independent human review.
- Keyboard traversal at 390px and 1440px used Tab and Enter from the start of the document to reach room, port equipment, evidence and return. Test events record focus and measured outline. The question-to-record/evidence links were exercised with all three questions. Back and Forward, direct hashes and reload were checked.
- Desktop and mobile tests with JavaScript disabled inspected essential Marine navigation, technical record text, evidence limitations, and the curated answers. The sample form validation runs were restricted to the native browser: 6 of 6 empty forms were rejected.

## Commercial checks and limits

The inspected Consulting navigation, Audit, Services, $500 Bluevine destination and manual action remain available. The payment page stayed in place beyond the earlier five-second redirect window. No payments, live inquiries or notification-delivery tests were performed. One inline-link spacing candidate from the Marine inquiry text still merits physical-device review.

## Visual evidence

Desktop and mobile screenshots cover all 16 nonredirecting top-level website pages. Historical captures, current product interactions, and the three-way review plates are in visual/. Native Book and actual Jeanneau report testing appear in their own sections. Independent human task timing, screen-reader and screen-magnifier sessions, real-device input, field INP and staging delivery remain open.

Machine-readable details are in browser-results.json, direct-products.json, keyboard-and-targets.json, source-verification.json and performance/.
