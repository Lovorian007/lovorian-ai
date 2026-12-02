# Browser and accessibility verification

Chrome 158.0.8127.37; device pixel ratio 1; six CSS viewport widths (320, 390, 768, 820, 1024, 1440). Desktop height 900px at 1440px, otherwise 844px. Tests used local port allocation and blocked external requests. CSS reduced motion was enabled for stable still captures.

## Automated results

- 90 page/viewport checks. 0 reported horizontal overflow.
- 535 discrete assertions. 0 failed. 0 unexpected runtime or harness errors.
- 131 unique origin-page/internal-link combinations checked against actual destinations and document IDs. 0 unresolved.
- 16 rendered text/background contrast samples. 0 below the sampled AA ratio.
- At 390px, 71 visible controls across the page captures had a bounding-box dimension below 24 CSS pixels. See per-control measurements and check applicability of spacing/inline exceptions.

## Forms and payment

- contact.html uses contact to POST to /thank-you.html. Fields have labels, Netlify markup and hidden form name inspected.
- marine-contact.html uses marine-contact to POST to /marine-thanks.html. Fields have labels, Netlify markup and hidden form name inspected.
- start-audit.html uses start-audit to POST to /audit-payment.html. Fields have labels, Netlify markup and hidden form name inspected.

## Evidence and limits

- Desktop and mobile screenshots include all 15 page routes, including the payment handoff and confirmations. Payment navigation to Bluevine was blocked at browser-request interception. The payment page specifies an automatic five-second refresh as well as the manual link. Actual processing, contact notification delivery and payment settlement require separately authorized staging verification.
- Keyboard actions exercised non-hotspot equipment selection, focus delivery, return, and all three guided questions. Arrow-key screen-reader modes, switch input, voice input and assistive-technology announcements on physical devices have not been independently evaluated.
- No-JavaScript checks loaded Marine, Boat Books, Pre-Survey Reports, Interactive JENICA, inquiry and Consulting directly with scripts disabled at 390px and 1440px. Evidence, records and all three answer articles were inspected in document flow.
- Sampled contrast ratios use computed opaque text and solid backgrounds. Gradients, imagery, outlines, translucent backgrounds and logo lettering require manual verification. Small target dimensions below 24 CSS pixels are candidates for evaluation against spacing and inline-text exceptions, not automatic WCAG failures.
- Full-page captures and before/after pairs are in screens/. Browser test details including widths, selectors, errors, forms and source links are in tests/browser-results.json. The served source was local HTML over loopback; this report does not separately verify Netlify route rewrites or settings.

## Review revision

d7e59f1eedc5d4344e61794eb86bd7c4fa3767cc. Compared the 38 captured source hashes against working-tree bytes and Git blobs, allowing Git text line-ending normalization. Mismatches: [].

## Keyboard-only traversal and client-side validation

- On the offline HTML copy, document-start Tab traversal reached Engine room in 12 Tab presses at 390px and 16 at 1440px. The next actionable link after each stage change was one Tab away. Enter opened the engine, record and evidence and then returned to the record. All eight focused controls showed a computed solid 3px gold outline.
- All three forms rejected an empty form locally at both widths and focused the first required field. Marine inquiry also announced the first validation error through its live message. See keyboard-and-targets.json.
- A second mobile geometry check on eight pages tested 24px circles around small target centers against adjacent targets. Overlap candidates: []. Inline links and responsive variants still merit human review.

## Visual inspection

- Compared desktop homepage, mobile finished Book, mobile equipment record and desktop Ask JENICA stills with Build 4. The desktop hero retains the original cover and headline; the mobile Book now places its viewing status above separate explorer and commission actions. In the equipment crop the serial and photographic uncertainty remain readable; in Ask JENICA the selected question stays visually distinct from the answer and source. The contact-sheet pairs are in screens/comparisons.
- These observations came from inspecting captured stills. Keyboard and form results above are automated Chrome interactions. No independent human task timing, production form submission, paid transaction or assistive-technology usability study was performed.
