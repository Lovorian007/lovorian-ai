from pathlib import Path
from html import escape
from zipfile import ZipFile, ZIP_DEFLATED
import json, os, subprocess
tools=Path(__file__).resolve().parent
out=Path(os.environ.get('FOUR_OUTPUT',tools.parent/'review-output'/'build-4')).resolve()
old='c8354b8c43a105997e7293f94c7b0547fb8f1931'
sha='30a8f72a273587a3ce8b365895d8a980c15d020f'
preview='https://6b0fa1efc17ddbec7d3a9f1f--lovorian-ai.netlify.app/'
css='body{font:16px/1.6 system-ui,sans-serif;color:#142336;background:#f4f4f5;max-width:1050px;margin:auto;padding:2rem}header{background:#0b1f3a;color:white;border-top:5px solid #c9a24b;padding:2rem}h1,h2,h3{font-family:Georgia,serif}table{border-collapse:collapse;width:100%}td,th{padding:.5rem;border-bottom:1px solid #bcc2cb;text-align:left}a{color:#13365a}code{overflow-wrap:anywhere}nav{display:flex;gap:1rem;flex-wrap:wrap}small{font-size:.82em}'
def page(title,body):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{css}</style></head><body><header>Lovorian Website 2027<h1>{title}</h1></header>{body}</body></html>'
captures=json.loads((out/'screens-4/browser-results.json').read_text())
baseline=json.loads((out/'screens-3/browser-results.json').read_text())
assert not captures['issues'] and not baseline['issues']
matrix=[
('Cover','Exact v7 Book cover verified by SHA-256 and responsive image selection in Chrome.'),
('Initial offer','The comprehensive digital Boat Book proposition appears in the first viewport at each tested width. Human comprehension remains unmeasured.'),
('Source cards','Five original labels and SVGs recovered and counted.'),
('Assembly','Frame sampling shows the source cards moving and the JENICA cover appearing. View the recorded browser trace.'),
('Reduced motion','No running assembly animations with reduced motion enabled. Five categories remain in visible text.'),
('Public full Book','Blocked: the original Book was recovered; clearance for the complete release is outstanding.'),
('Download full Book','Blocked: the private Book archive is excluded from the public website and source ZIP.'),
('Public offline edition','Blocked: no cleared visitor download to extract. The recovered private edition independently passed a clean offline launch.'),
('Engine room','Keyboard activation opens the engine-room stage and moves focus.'),
('Port engine','Selecting Port engine opens the corresponding equipment record.'),
('Record fields','Browser assertions checked John Deere, 4045TFM50, CD4045C038226 and port hull, aft cabin under bunk against source page 1.'),
('Documentary source','Source title, recorded date 02.09.20 and page 1 are preserved. The evidence is identified as a transcription.'),
('Photographic association','The warning remains immediately above the image; the standalone image also carries a caption below its original pixels.'),
('Return to record','Pointer and keyboard return controls restore the record. Refresh, Back and Forward restored the selected stage.'),
('Third guided answer','The third answer explicitly states the photograph has no verified link.'),
('Question return','The selected third answer remained displayed and focus returned to its question.'),
('Keyboard path','Sequential Enter and Tab activation completed the journey. Space operated the menu; Shift+Tab restored menu focus.'),
('Mobile navigation','Menu, selected panel and evidence controls remained usable at the tested widths.'),
('Consulting','Consulting links to Audit, Services, Contact and Marine. Required fields prevented empty form submissions; payment destination was inspected only.'),
('Browser assets','No failed same-origin HTTP responses or uncaught page errors were observed on tested pages.'),
('Privacy boundary','Reviewed the site export allowlist and original Book inventory; no full Book, private source papers or document previews were included in the public new files.'),
('Frozen Build 3','Separate development branch and draft PR. Remote Build 3 ref remained at c8354b8 and main at 08e534d.'),
('Responsive layout','No document overflow detected on 15 pages at four widths or in the tested equipment states.'),
('Offline dependencies','Recovered original opened from JENICA.html with network disabled. All 13 chapters loaded, gallery image opened and propulsion model was found. The public site ZIP also passed file-based JENICA interaction tests.')]
rows=[(f'T{i:02}',name,'Blocked' if desc.startswith('Blocked:') else 'Passed',desc) for i,(name,desc) in enumerate(matrix,1)]
report='<p>21 passed · 3 blocked. Final approval pending P0 public Book clearance.</p><table><tr><th>ID</th><th>Feature</th><th>Result</th><th>Evidence</th></tr>'+''.join('<tr>'+''.join('<td>'+escape(t)+'</td>' for t in row)+'</tr>' for row in rows)+'</table>'
report+=f'<h2>Test conditions</h2><p>Playwright, headless Chromium {captures["browser"]}; 320×844, 390×844, 768×844 and 1440×900. {len(captures["results"])} Build 4 page-width combinations and {len(baseline["results"])} comparative Build 3 checks. Browser capture command: node capture-four.cjs LOCAL_BASE 4, repeated for revision 3. Test inputs were served from a clean extraction of the generated Build 4 ZIP. Network-disabled file tests used local Chrome separately. Hosted preview routes were checked with anonymous GET. No live submissions or paid transactions.</p><p>Manual inspection covered cover-source identity, the first page of the historical specification, asset and privacy inventory, composition and selected desktop/mobile frames. Targeted browser assertions do not certify WCAG conformance, screen-reader compatibility or human task timing.</p><p>Existing payment caveat: the inherited audit-payment HTML includes a five-second refresh to Bluevine alongside its manual payment button. Build 4 preserved both pending separate payment direction.</p>'
(out/'test-report.html').write_text(page('Build 4 validation matrix',report),encoding='utf8')
(out/'test-matrix.json').write_text(json.dumps(rows,indent=2))
recovery="""<h2>Recovered from the November 2026 Marine v7 source</h2><ul>
<li>Full original Book: lovorian-marine-site-v7.zip → site-v7/jenica-book/JENICA.html, book/ and assets/. Its README identifies a public sample and specifies opening JENICA.html. Separate customer distributions were found in Downloads; no customer files or Coral Queen II materials were imported.</li>
<li>Cover: jenica-book/assets/cover/jenica-cover.jpg and site-v7/assets/jenica-cover.jpg are identical, SHA-256 41e152ab3b30b30848215b8eff0a824bbc038b4963be0a5a50ef730922ec17d2. Desktop source copied intact. Smaller WebP is a proportional resize without artwork changes. Exact cover provenance is established; photographic authorship and capture authenticity were not independently verified.</li>
<li>Five cards: site-v7/index.html, records section. Original labels, icons, rotations, offsets, gather and bookin keyframes, six-second duration and staggered delays 0/.2/.35/.5/.65 seconds retained. Original desktop pixel offsets scale with the container. Playback runs once on entry and can be replayed. Reduced-motion and mobile present all categories. The final original Book-shaped panel now includes its real cover.</li>
<li>Build 1 d704c74 contained an unused cover copy. Build 2 e68a18a removed it from the served tree. Build 3 retained the foredeck, three-stage sequence and explorer. Its 33-file export omitted the full standalone Book. The reference archive remained intact throughout.</li></ul>
<h2>Publication boundary</h2><p>The original sample still has a populated owner/managing-owner field, vessel identifiers, 667 photographs and 64 document-preview images. Earlier approvals covered the specific preview photos and documentary engine record. The current directive identifies the cover for use. No full-edition release manifest was established. The owner confirmed eventual full website access remains required. Complete online and download actions are shown as awaiting clearance; they do not lead to an imitation or a private file.</p>
<h2>Technical changes and assumptions</h2><p>Changes affect index.html, boat-books.html, jenica.html, Marine CSS and JavaScript, the full and small cover image, and the qualified engine-room image. A caption strip was appended below the original candidate photograph so a standalone view preserves its uncertainty. Native history entries preserve equipment links, refresh and guided return. The original offline Book and earlier reference files remain intact.</p>
<p>Engineering choices: run the assembly once rather than looping; keep the finished cover visible; keep private Book navigation and downloads unavailable pending clearance. No new vessel facts, AI system, form endpoint or payment integration was introduced.</p>"""
(out/'source-recovery.html').write_text(page('Build 4 source recovery',recovery),encoding='utf8')
items=[('Marine homepage','home','home'),('JENICA cover photograph','cover','cover'),('Boat Book product presentation','product','product'),('Five cards · initial','initial','initial'),('Five cards · gathering','initial','intermediate'),('Five cards · assembled','initial','completed'),('Full Book access and chapter navigation','book','book'),('Offline edition access','offline','offline'),('Engine room selection','engine','engine'),('Port-engine record','record','record'),('Evidence and photograph warning','evidence','evidence'),('Third guided answer','question','question'),('Return to the selected question','return','return'),('Consulting navigation','consulting','consulting')]
sheets=[]
for title,before,after in items:
 for width,height in [(390,844),(1440,900)]:
  cols=''
  for n,rev,key in [(3,old,before),(4,sha,after)]:
   cols+=f'<figure><figcaption>Build {n} · {rev[:10]}</figcaption><img src="screens-{n}/{width}-{key}.png"></figure>'
  note='Full Book and public offline download remain blocked. This comparison shows the visible access states.' if after in ('book','offline') else ('Build 3 shows the prior three-stage illustration. Build 4 shows the recovered source-card sequence.' if after in ('initial','intermediate','completed') else '')
  route='Consulting' if after=='consulting' else 'JENICA explorer' if after in ('book','engine','record','evidence','question','return') else 'Marine homepage'
  sheets.append(f'<section><header>LOVORIAN WEBSITE 2027 · VISUAL REVIEW<h1>{title}</h1>{route} · {width} × {height} viewport</header><main>{cols}</main><footer>{note}<br>Build 3 {old}<br>Build 4 {sha}</footer></section>')
(out/'comparison.html').write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><style>@page{size:1000px 820px;margin:0}*{box-sizing:border-box}body,figure{margin:0;font:15px Arial}section{height:820px;padding:24px;break-after:page}section:last-child{break-after:auto}header{background:#0b1f3a;color:white;padding:14px 20px;border-top:4px solid #c9a24b}h1{font:32px Georgia;margin:6px 0}main{display:flex;gap:22px}figure{width:50%}figcaption{padding:9px 0}img{width:100%;height:565px;object-fit:contain;object-position:center top}footer{font:12px/1.4 Arial;color:#364454}</style>'+''.join(sheets),encoding='utf8')
subprocess.run(['node',str(tools/'print-four.cjs'),str(out)],check=True)
if (tools/'four-routes.json').is_file(): (out/'hosted-routes.json').write_bytes((tools/'four-routes.json').read_bytes())
gallery='<ul>'+''.join(f'<li><a href="screens-4/{p.name}">{p.stem}</a></li>' for p in sorted((out/'screens-4').glob('*.png')))+'</ul>'
with ZipFile(out/'screenshots.zip','w',ZIP_DEFLATED) as z:
 for f in (out/'screens-4').glob('*.png'):z.write(f,f.name)
(out/'index.html').write_text(page('Build 4 · Consultant review',f'<p>Website branch codex/lovorian-build-4 · 1 December 2026 · commit <code>{sha}</code>. Previous reviewed commit <code>{old}</code>.</p><p><b>Review candidate. Final approval blocked until the full original Book is cleared for publication and download.</b></p><nav><a href="{preview}">Frozen website</a><a href="{preview}jenica">JENICA explorer</a><a href="https://github.com/Lovorian007/lovorian-ai/pull/3">Website PR #3</a></nav><h2>Evaluate offline</h2><p>Download both attachments. Read the comparison PDF, then extract the site ZIP and open index.html. The source ZIP excludes the full private Book.</p><nav><a href="Build-4-Visual-Review.pdf">Visual review PDF</a><a href="website-source.zip">Offline website ZIP</a><a href="screens-4/assembly-trace.zip">Assembly playback · Playwright trace</a></nav><p>Use Playwright show-trace with the downloaded trace to inspect recorded frames of the running six-second assembly.</p><nav><a href="test-report.html">T01–T24 test report</a><a href="test-matrix.json">JSON matrix</a><a href="hosted-routes.json">Hosted routes</a><a href="source-recovery.html">Source recovery and limitations</a><a href="screenshots.zip">Screenshot ZIP</a><a href="screens-4/browser-results.json">Browser results</a></nav><h2>Priorities for review</h2><ol><li>Decide the release manifest and redactions for full online/offline Book access.</li><li>Review the authentic cover and five inputs at mobile and desktop sizes.</li><li>Review evidence qualifications, browser history and guided return; verify consulting remains accessible.</li></ol><h2>Individual captures</h2>'+gallery),encoding='utf8')

