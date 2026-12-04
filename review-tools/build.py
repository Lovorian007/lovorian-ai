"""Generate the review-only portal from frozen, allowlisted website revisions."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from html import escape
import json, os, shutil, subprocess, sys
TOOLS = Path(__file__).resolve().parent
OUT = TOOLS.parent / 'review-output'
PREVIEW = 'https://deploy-preview-1--lovorian-ai.netlify.app'
SNAPSHOT = 'https://6b0f9bdab4f650efb5c4b66c--lovorian-ai.netlify.app'
PR = 'https://github.com/Lovorian007/lovorian-ai/pull/1'
revisions = {2:'4acb8776dc536f0be744609be4f9f693b7e15d26',3:'c8354b8c43a105997e7293f94c7b0547fb8f1931'}
pages = 'index boat-books jenica pre-survey marine-contact marine-thanks consulting audit services about work contact start-audit audit-payment thank-you'.split()
assets = ['consulting-responsive.css','lovorian-digital-presence-audit.pdf','lovorian-phoenix-logo.png','lucas-headshot-final.png'] + ['marine/'+s for s in ['arrangement.png','engine-room.jpg','vessel-deck.jpg','site.js','site.css','fonts.css','fonts/fraunces-latin-opsz-italic.woff2','fonts/fraunces-latin-opsz-normal.woff2','fonts/public-sans-latin-wght-normal.woff2','fonts/LICENSE-fraunces.txt','fonts/LICENSE-publicsans.txt']]
css = """*{box-sizing:border-box}body{background:#f4f4f5;color:#192230;margin:0;font:16px/1.6 system-ui,sans-serif}main,header{max-width:1160px;margin:auto;padding:2rem clamp(1rem,5vw,4rem)}header{background:#0b1f3a;color:white;border-top:5px solid #c9a24b}h1,h2,h3{font-family:Georgia,serif;line-height:1.15}h1{font-size:clamp(2.2rem,5vw,4rem)}h2{font-size:2rem}section{border-top:1px solid #bcc0c8;margin:2rem 0;padding-top:1rem}a{color:#0b355e;text-underline-offset:.2rem}header a{color:#fff}nav{display:flex;gap:.5rem 1rem;flex-wrap:wrap}code{overflow-wrap:anywhere}img{object-fit:contain;max-width:100%;height:auto}table{border-collapse:collapse;width:100%}td,th{padding:.4rem;text-align:left;border-bottom:1px solid #c0c5cc}summary{cursor:pointer;padding:.6rem}.marks{background:#0b1f3a;padding:1rem;display:flex;align-items:center;gap:2rem;flex-wrap:wrap}.marks img{width:170px}.compare{display:grid;grid-template-columns:1fr 1fr;gap:1rem}.compare img{max-height:240px;object-position:top}"""
def link(url,label):return f'<a href="{escape(str(url),quote=True)}">{escape(label)}</a>'
def doc(title,body):return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>{title}</title><style>{css}</style></head><body><header><p>Lovorian Website 2027</p><h1>{title}</h1></header><main>{body}</main></body></html>'
def pack(target,files,base):
 with ZipFile(target,'w',ZIP_DEFLATED) as z:
  for f in sorted(files):z.write(f,f.relative_to(base))
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
def capture(n):
 sha=revisions[n]; dest=OUT/f'build-{n}'; imgs=dest/'screens';imgs.mkdir(parents=True,exist_ok=True)
 files=[p+'.html' for p in pages]+['robots.txt','sitemap.xml']+['assets/'+a for a in assets]
 if n==3:files.append('assets/marine/official-logo.webp')
 subprocess.run(['git','fetch','--depth=1','--no-tags','https://github.com/Lovorian007/lovorian-ai.git',sha],check=True)
 with TemporaryDirectory() as t:
  site=Path(t)
  for name in files:
   f=site/name;f.parent.mkdir(parents=True,exist_ok=True)
   f.write_bytes(subprocess.check_output(['git','show',sha+':'+name]))
  # Package the public website files only. Internal notes and Git data are excluded.
  if n==3:
   pack(dest/'website-source.zip',[site/name for name in files],site)
   for name in ['assets/marine/official-logo.webp','assets/lovorian-phoenix-logo.png']:shutil.copy(site/name,dest)
  http=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=site))
  Thread(target=http.serve_forever,daemon=True).start()
  try:subprocess.run(['node',str(TOOLS/('capture.cjs' if n==3 else 'history.cjs')),f'http://127.0.0.1:{http.server_port}'],cwd=site,env={**os.environ,'CAPTURE_DIR':str(imgs)},check=True)
  finally:http.shutdown()
 return dest
def gallery(dest):
 return '<ul>'+''.join('<li>'+link('screens/'+f.name,f.stem.split('-',1)[1].replace('-',' ').title()+' · '+f.stem.split('-')[0]+' × '+('900' if f.name.startswith('1440') else '844'))+' · <a download href="screens/'+f.name+'">Download PNG</a></li>' for f in sorted((dest/'screens').glob('*.png')))+'</ul>'
for n in revisions:
 dest=capture(n)
 (dest/'index.html').write_text(doc('Build '+str(n)+' visual evidence','<p>Reviewed source <code>'+revisions[n]+'</code>. Full-page images use the stated viewport. Named section images are cropped to the section. Rendered from the pinned revision in headless Chromium.</p>'+gallery(dest)),encoding='utf8')
dest=OUT/'build-3'
for name in ['local-checks.json','staging-checks.json']:shutil.copy(TOOLS/name,dest)
stats=json.loads((dest/'staging-checks.json').read_text())
runs=stats['runs'];sections={}
def screenshots(names):return ' · '.join(link('build-3/screens/'+n+'.png',n.replace('-',' ')) for n in names)
sections['Live Website']='<p>'+link(PREVIEW,'Open website PR preview')+' · '+link(SNAPSHOT,'Frozen website deployment')+' · '+link(PR,'Website PR #1')+'</p><nav>'+''.join(link(SNAPSHOT+'/'+('' if p=='index' else p),p.replace('-',' ').title()) for p in pages)+'</nav>'
sections['Visual Design']='<p>'+link('build-3/index.html','View or download individual screenshots of all 15 pages and interaction states')+'</p>'
for view in [390,1440]:
 for slug in ['index','jenica-record']:
  sections['Visual Design']+=f'<h3>{slug} · {view}px</h3><div class="compare">'+''.join(f'<figure><a href="build-{n}/screens/{view}-{slug}.png"><img loading="lazy" src="build-{n}/screens/{view}-{slug}.png" alt="Build {n} {slug}"><figcaption>Build {n} · Full image</figcaption></a></figure>' for n in [2,3])+'</div>'
sections['Brand Identity']='<div class="marks"><img src="build-3/official-logo.webp" alt="Official Marine Intelligence logo"><img src="build-3/lovorian-phoenix-logo.png" alt="Consulting Phoenix"></div><p>The owner-supplied Marine logo is served locally in its original proportions. Consulting retains the Phoenix. Fraunces carries editorial headings and Public Sans carries labels and body copy.</p><p>Navy #0B1F3A for navigation, gold #C9A24B for CTAs and selection, charcoal #2B2D30 for text, white #FFFFFF and neutral #F4F4F5 for reading surfaces, and technical ink #061426 for JENICA.</p>'+screenshots([f'{v}-{s}' for v in [1440,390] for s in ['header','footer']])
sections['JENICA Experience']='<p>The equipment record transcribes the 02.09.20 specification, page 1. It records John Deere 4045TFM50, serial CD4045C038226. Current nameplate and candidate photograph identification remain unverified. The aft zone is illustrative. Only the transcription is public. Propulsion and the Source Library are available; other named chapters await clearance.</p><nav>'+''.join(link(SNAPSHOT+'/jenica#'+x,x.replace('-',' ').title()) for x in ['room','engine','record','evidence','ask','answer-1','answer-2','answer-3','chapters'])+'</nav><p>'+screenshots(['1440-'+s for s in ['jenica','jenica-engine','jenica-record','jenica-evidence','return-record','ask-1','ask-2','ask-3','linked-evidence','return-question','jenica-chapter-index']])+'</p>'
sections['Mobile Experience']='<p>After selection, the compact location controls stay available. Returning to Overview restores the whole arrangement. Returning from linked evidence restores the selected question and its focus.</p>'+screenshots(['390-'+s for s in ['jenica','jenica-engine','jenica-record','jenica-evidence','return-record','return-question','showcase','records-to-book']]+['820-jenica-'+s for s in ['engine','record','evidence']])
sections['Technical Verification']=f"""<p>Automated local Chrome checks covered 15 pages at 320, 390, 768, 820, 1024 and 1440px. All 90 page-width checks passed. Checks included keyboard activation and focus for each equipment step, named controls, question return, reduced motion, JavaScript-disabled evidence and navigation, local links, font loading and empty-form validation.</p><p>All 30 clean and HTML route requests returned 200 directly on the Netlify website preview. Marine and Consulting form identifiers and rendered success paths were inspected. No delivery test or payment was performed.</p><p>Chrome {stats['browser']}, headless, three fresh contexts at each of 390×844 and 1440×900, unthrottled network and CPU. Homepage followed by JENICA, sampled after fonts and a one-second settling interval. Observed LCP {min(r['lcp'] for r in runs):.0f}–{max(r['lcp'] for r in runs):.0f} ms. Maximum CLS {max(r['cls'] for r in runs):.4f}. Automated three-click equipment-to-evidence time {min(r['automatedJourneyMs'] for r in runs if 'automatedJourneyMs' in r)}–{max(r['automatedJourneyMs'] for r in runs if 'automatedJourneyMs' in r)} ms after readiness. Build 2 mobile homepage CLS was about 0.092; Build 3 reserves logo dimensions and sets mobile navigation geometry before deferred JS. Causation was not isolated.</p><p>Manual review covers the supplied logo artwork and sample rendered captures. Screen-reader, cross-browser, human timing and field INP testing remain open. These checks do not establish WCAG conformance.</p>"""+link('build-3/local-checks.json','Responsive and keyboard results')+' · '+link('build-3/staging-checks.json','Individual Netlify route, form and performance results')
sections['Changes Since Previous Build']='<p>Across six Marine pages, official artwork replaces the assembled lockup. On the homepage, a selected engine record and its documentary source appear alongside the plan. Illustrated source cards resolve into a Boat Book. On JENICA, the drawing and detail panel share a workspace, mobile selection compacts the plan, and the guided answer panel replaces the FAQ. Chapter labels distinguish accessible records from restricted ones. Consulting pricing, routes and payment destination are retained.</p>'
sections['Outstanding Issues']='<p><b>Verified finding.</b> Only the historical specification establishes the documented serial. The candidate photo lacks a verified equipment link.</p><p><b>Owner decisions.</b> Official Marine artwork and Build 3 preview are approved. The vessel photos have preview clearance. Production launch needs separate approval.</p><p><b>Engineering assumption.</b> The aft-area drawing provides approximate orientation. A transcription can communicate approved facts while the original is restricted.</p><p><b>Proposed for owner and consultant review.</b> A confirmed nameplate image, a cleared service entry and a cleared original specification excerpt would extend the demonstration. These records remain outside this build.</p><p><b>Launch checks.</b> Photo and chapter clearance, human task testing, assistive technology coverage, field performance and end-to-end form delivery remain outstanding. Consultant scoring remains open.</p>'
sections['Downloadable Review Materials']='<p>'+ ' · '.join(link('build-3/'+f,l) for f,l in [('evaluation.zip','Evaluation evidence'),('website-source.zip','Sanitized website source'),('screenshots.zip','All Build 3 screenshots'),('local-checks.json','Responsive checks'),('staging-checks.json','Staging checks'),('notes.html','Brand, change and implementation notes')])+'</p>'
sections['Build History']='<p>'+link('build-2/index.html','Build 2 screenshots from the previous reviewed revision')+f' · <code>{revisions[2]}</code></p><p>'+link('build-3/index.html','Build 3 screenshots')+f' · <code>{revisions[3]}</code></p>'
body=f'<p>1 December 2026 · Development branch <code>codex/lovorian-marine-2027</code> · Ready for consultant evaluation. Launch approval outstanding.</p><p>Frozen website commit <code>{revisions[3]}</code></p><nav>'+''.join(link('#section-'+str(i),name) for i,name in enumerate(sections))+'</nav>'+''.join(f'<section id="section-{i}"><h2>{name}</h2>{value}</section>' for i,(name,value) in enumerate(sections.items()))
(OUT/'index.html').write_text(doc('Build 3 · Consultant review',body),encoding='utf8')
(dest/'notes.html').write_text(doc('Build 3 implementation notes',f'<p>{revisions[3]}</p>'+sections['Changes Since Previous Build']+sections['Outstanding Issues']+'<p>Fraunces and Public Sans. Navy #0B1F3A, gold #C9A24B, charcoal #2B2D30, white #FFFFFF, neutral #F4F4F5 and technical ink #061426.</p>'),encoding='utf8')
pack(dest/'screenshots.zip',(dest/'screens').glob('*.png'),dest)
pack(dest/'evaluation.zip',[dest/'index.html',dest/'notes.html',dest/'local-checks.json',dest/'staging-checks.json',*(dest/'screens').glob('*.png')],dest)
(OUT/'robots.txt').write_text('User-agent: *\nDisallow: /\n')


# Keep Build 2 and Build 3 galleries; generate Build 4 in a distinct revision directory.
subprocess.run([sys.executable, str(TOOLS/'four.py')], check=True)
subprocess.run([sys.executable, str(TOOLS/'four-report.py')], check=True)
landing=OUT/'index.html'
landing.write_text(landing.read_text(encoding='utf8').replace('<main>', '<main><p><a href="build-4/">Open the latest Build 4 consultant review</a></p>', 1), encoding='utf8')

# Serve the consultant's frozen recordings and original-resolution captures.
# Only files covered by the sanitized handoff manifest enter the preview.
from hashlib import sha256
for number in (5, 6):
    evidence = TOOLS.parent / 'review-evidence' / f'build-{number}'
    review = OUT / f'build-{number}'
    review.mkdir(parents=True, exist_ok=True)
    manifest = 'MANIFEST.sha256'
    entries = []
    for line in (evidence / manifest).read_text(encoding='utf8').splitlines():
        expected, name = line.split('  ', 1)
        source = (evidence / name).resolve()
        if evidence.resolve() not in source.parents or sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Invalid Build {number} evidence: {name}')
        entries.append(name)
    entries.append(manifest)
    with ZipFile(review / f'Build-{number}-Consultant-Handoff.zip', 'w', ZIP_DEFLATED) as handoff:
        for name in entries:
            destination = review / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(evidence / name, destination)
            handoff.write(destination, name)
# Keep the manifest and reviewed index byte-identical to the offline copy.
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-5/">Open the Build 5 consultant review</a> · '
    '<a href="build-5/Build-5-Consultant-Handoff.zip">Download the Build 5 handoff</a></p>', 1
).replace('latest Build 4 consultant review', 'archived Build 4 consultant review'), encoding='utf8')

landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-6/">Open the Build 6 consultant review</a> · '
    '<a href="build-6/Build-6-Consultant-Handoff.zip">Download the Build 6 handoff</a></p>', 1
), encoding='utf8')


# Publish Build 7 visual evidence. The interactive website and internal ZIP are delivered privately.
evidence = TOOLS.parent / 'review-evidence/build-7'
review = OUT / 'build-7'
review.mkdir(parents=True, exist_ok=True)
permitted_types = {'.html', '.md', '.txt', '.jpg', '.png', '.mp4'}
for line in (evidence / 'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
    expected, name = line.split('  ', 1)
    source = (evidence / name).resolve()
    if (evidence.resolve() not in source.parents or source.suffix not in permitted_types
            or sha256(source.read_bytes()).hexdigest() != expected):
        raise ValueError(f'Unexpected Build 7 evidence file: {name}')
    destination = review / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
shutil.copyfile(evidence / 'MANIFEST.sha256', review / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-7/">Open the Build 7 consultant evidence</a></p>', 1
), encoding='utf8')

# Release-safe Build 8 consultant evidence. The full website and its internal ZIP stay offline.
evidence8 = TOOLS.parent / 'review-evidence/build-8'
review8 = OUT / 'build-8'
review8.mkdir(parents=True, exist_ok=True)
permitted8 = {'.html', '.jpg', '.mp4', '.pdf'}
with ZipFile(review8 / 'Build-8-Public-Evidence.zip', 'w', ZIP_DEFLATED) as bundle:
    for row in (evidence8 / 'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
        digest, name = row.split('  ', 1)
        source = (evidence8 / name).resolve()
        if source.parent != evidence8.resolve() or source.suffix not in permitted8 or sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected Build 8 review asset: {name}')
        shutil.copyfile(source, review8 / name)
        bundle.write(source, name)
    bundle.write(evidence8 / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(evidence8 / 'MANIFEST.sha256', review8 / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-8/">Open the Build 8 cinematic consultant review</a></p>', 1
), encoding='utf8')

# Build 9 evidence is exported from the screened edition. The complete website is delivered privately.
evidence9 = TOOLS.parent / 'review-evidence/build-9'
review9 = OUT / 'build-9'
review9.mkdir(parents=True, exist_ok=True)
allowed9 = {f'{k}-{width}.{extension}' for k in 'ABCD' for width in (390, 1440) for extension in ('mp4', 'jpg')} | {'index.html', 'technical.html'}
names9 = set()
with ZipFile(review9 / 'Build-9-Public-Evidence.zip', 'w', ZIP_DEFLATED) as bundle:
    for line in (evidence9 / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        digest, name = line.split('  ', 1)
        source = evidence9 / name
        if name not in allowed9 or name in names9 or sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError('Unexpected Build 9 evidence file: ' + name)
        names9.add(name)
        shutil.copyfile(source, review9 / name)
        bundle.write(source, name)
    if names9 != allowed9:
        raise ValueError('Incomplete Build 9 public evidence')
    bundle.write(evidence9 / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(evidence9 / 'MANIFEST.sha256', review9 / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-9/">Open the Build 9 consultant review</a></p>', 1
), encoding='utf8')

# Commit-specific evidence for the Build 9 UTF-8 polish.
encoding_source = TOOLS.parent / 'review-evidence/build-9-utf8'
encoding_output = OUT / 'build-9-utf8'
encoding_output.mkdir(parents=True, exist_ok=True)
allowed_encoding = {f'{key}-{width}.{ext}' for key in 'ABCD' for width in (390, 1440) for ext in ('mp4', 'jpg')}
allowed_encoding.update({f'{key}-{width}.{ext}' for key, ext in [('cta', 'png'), ('homepage', 'jpg')] for width in (390, 1440)})
allowed_encoding.update({'index.html', 'verification.json'})
exported_encoding = set()
with ZipFile(encoding_output / 'Build-9-UTF8-Public-Evidence.zip', 'w', ZIP_DEFLATED) as bundle:
    for line in (encoding_source / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        digest, name = line.split('  ', 1)
        source = encoding_source / name
        if name not in allowed_encoding or name in exported_encoding or sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError('Unexpected Build 9 encoding evidence: ' + name)
        exported_encoding.add(name)
        shutil.copyfile(source, encoding_output / name)
        bundle.write(source, name)
    if exported_encoding != allowed_encoding:
        raise ValueError('Incomplete Build 9 encoding evidence')
    bundle.write(encoding_source / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(encoding_source / 'MANIFEST.sha256', encoding_output / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-9-utf8/">Open the corrected Build 9 review</a></p>', 1
), encoding='utf8')

# Build 10 screened photographic and motion evidence.
build10_source = TOOLS.parent / 'review-evidence/build-10'
build10_output = OUT / 'build-10'
build10_output.mkdir(exist_ok=True, parents=True)
build10_names = {f'{concept}-{width}.{ext}' for concept in 'ABCD' for width in (390, 1440) for ext in ('mp4', 'jpg')}
build10_names.update({'B-390-overview.jpg', 'B-1440-overview.jpg', 'index.html', 'verification.json'})
build10_manifest = build10_source / 'MANIFEST.sha256'
seen = set()
with ZipFile(build10_output / 'Build-10-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in build10_manifest.read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in build10_names or name in seen:
            raise ValueError('Unexpected Build 10 evidence member ' + name)
        source = build10_source / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 10 evidence member ' + name)
        seen.add(name)
        shutil.copyfile(source, build10_output / name)
        archive.write(source, name)
    if seen != build10_names:
        raise ValueError('Incomplete Build 10 review')
    archive.write(build10_manifest, 'MANIFEST.sha256')
shutil.copyfile(build10_manifest, build10_output / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-10/">Open the Build 10 cinematic consultant review</a></p>', 1
), encoding='utf8')

# Build 11 screened evidence only.
build11_input = TOOLS.parent / 'review-evidence/build-11'
build11_out = OUT / 'build-11'
build11_out.mkdir(parents=True, exist_ok=True)
allowed11 = {f'{kind}-{width}.{ext}' for kind in 'PDBA' for width in (390, 1440) for ext in ('jpg', 'mp4')}
allowed11.update({'index.html', 'verification.json'})
seen11 = set()
with ZipFile(build11_out / 'Build-11-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build11_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed11 or name in seen11:
            raise ValueError('Unexpected Build 11 member ' + name)
        source = build11_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 11 evidence ' + name)
        seen11.add(name)
        shutil.copyfile(source, build11_out / name)
        archive.write(source, name)
    if seen11 != allowed11:
        raise ValueError('Incomplete Build 11 evidence')
    archive.write(build11_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build11_input / 'MANIFEST.sha256', build11_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-11/">Open the Build 11 consultant review</a></p>', 1
), encoding='utf8')

# Build 12 uses photographic review evidence only.
build12_input = TOOLS.parent / 'review-evidence/build-12'
build12_out = OUT / 'build-12'
build12_out.mkdir(parents=True, exist_ok=True)
allowed12 = {f'{view}-{width}.jpg' for view in ('tour','previous','exterior','arrangement','cutaway') for width in (390,1440)}
allowed12.update({f'atlas-{width}.{ext}' for width in (390,1440) for ext in ('mp4','jpg')})
allowed12.update({'tour-390.mp4','tour-1440.mp4','index.html','verification.json'})
seen12 = set()
with ZipFile(build12_out / 'Build-12-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build12_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed12 or name in seen12:
            raise ValueError('Unexpected Build 12 member ' + name)
        source = build12_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 12 evidence ' + name)
        seen12.add(name)
        shutil.copyfile(source, build12_out / name)
        archive.write(source, name)
    if seen12 != allowed12:
        raise ValueError('Incomplete Build 12 evidence')
    archive.write(build12_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build12_input / 'MANIFEST.sha256', build12_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-12/">Open the Build 12 consultant review</a></p>', 1
), encoding='utf8')

# Build 13 uses photographic review evidence only.
build13_input = TOOLS.parent / 'review-evidence/build-13'
build13_out = OUT / 'build-13'
build13_out.mkdir(parents=True, exist_ok=True)
allowed13 = {f'{view}-{width}.jpg' for view in ('tour','previous','exterior','arrangement','cutaway') for width in (390,1440)}
allowed13.update({f'atlas-{width}.{ext}' for width in (390,1440) for ext in ('mp4','jpg')})
allowed13.update({'tour-390.mp4','tour-1440.mp4','index.html','verification.json'})
seen13 = set()
with ZipFile(build13_out / 'Build-13-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build13_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed13 or name in seen13:
            raise ValueError('Unexpected Build 13 member ' + name)
        source = build13_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 13 evidence ' + name)
        seen13.add(name)
        shutil.copyfile(source, build13_out / name)
        archive.write(source, name)
    if seen13 != allowed13:
        raise ValueError('Incomplete Build 13 evidence')
    archive.write(build13_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build13_input / 'MANIFEST.sha256', build13_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-13/">Open the Build 13 consultant review</a></p>', 1
), encoding='utf8')

# Build 14 uses photographic review evidence only.
build14_input = TOOLS.parent / 'review-evidence/build-14'
build14_out = OUT / 'build-14'
build14_out.mkdir(parents=True, exist_ok=True)
allowed14 = ['index.html', 'journey-1440.mp4', 'journey-390.mp4', 'screened-arrangement-1440.jpg', 'screened-arrangement-390.jpg', 'screened-exterior-1440.jpg', 'screened-exterior-390.jpg', 'verification.json']
allowed14 = set(allowed14)
seen14 = set()
with ZipFile(build14_out / 'Build-14-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build14_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed14 or name in seen14:
            raise ValueError('Unexpected Build 14 member ' + name)
        source = build14_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 14 evidence ' + name)
        seen14.add(name)
        shutil.copyfile(source, build14_out / name)
        archive.write(source, name)
    if seen14 != allowed14:
        raise ValueError('Incomplete Build 14 evidence')
    archive.write(build14_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build14_input / 'MANIFEST.sha256', build14_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-14/">Open the Build 14 consultant review</a></p>', 1
), encoding='utf8')

# Build 15 uses photographic review evidence only.
build15_input = TOOLS.parent / 'review-evidence/build-15'
build15_out = OUT / 'build-15'
build15_out.mkdir(parents=True, exist_ok=True)
allowed15 = set(['index-390.jpg', 'index-1440.jpg', 'boat-books-390.jpg', 'boat-books-1440.jpg', 'guides-390.jpg', 'guides-1440.jpg', 'evidence-method-390.jpg', 'evidence-method-1440.jpg', 'jenica-case-study-390.jpg', 'jenica-case-study-1440.jpg', 'pre-survey-390.jpg', 'pre-survey-1440.jpg', 'verification.json', 'index.html'])
seen15 = set()
with ZipFile(build15_out / 'Build-15-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build15_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed15 or name in seen15:
            raise ValueError('Unexpected Build 15 member ' + name)
        source = build15_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 15 evidence ' + name)
        seen15.add(name)
        shutil.copyfile(source, build15_out / name)
        archive.write(source, name)
    if seen15 != allowed15:
        raise ValueError('Incomplete Build 15 evidence')
    archive.write(build15_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build15_input / 'MANIFEST.sha256', build15_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-15/">Open the Build 15 consultant review</a></p>', 1
), encoding='utf8')

# Build 16 uses photographic review evidence only.
build16_input = TOOLS.parent / 'review-evidence/build-16'
build16_out = OUT / 'build-16'
build16_out.mkdir(parents=True, exist_ok=True)
allowed16 = set(['index-390.jpg', 'index-1440.jpg', 'boat-books-390.jpg', 'boat-books-1440.jpg', 'guides-390.jpg', 'guides-1440.jpg', 'evidence-method-390.jpg', 'evidence-method-1440.jpg', 'jenica-case-study-390.jpg', 'jenica-case-study-1440.jpg', 'pre-survey-390.jpg', 'pre-survey-1440.jpg', 'about-390.jpg', 'about-1440.jpg', 'verification.json', 'index.html'])
seen16 = set()
with ZipFile(build16_out / 'Build-16-Public-Evidence.zip', 'w', ZIP_DEFLATED) as archive:
    for line in (build16_input / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines():
        expected, name = line.split('  ', 1)
        if name not in allowed16 or name in seen16:
            raise ValueError('Unexpected Build 16 member ' + name)
        source = build16_input / name
        if sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('Changed Build 16 evidence ' + name)
        seen16.add(name)
        shutil.copyfile(source, build16_out / name)
        archive.write(source, name)
    if seen16 != allowed16:
        raise ValueError('Incomplete Build 16 evidence')
    archive.write(build16_input / 'MANIFEST.sha256', 'MANIFEST.sha256')
shutil.copyfile(build16_input / 'MANIFEST.sha256', build16_out / 'MANIFEST.sha256')
landing.write_text(landing.read_text(encoding='utf8').replace(
    '<main>', '<main><p><a href="build-16/">Open the Build 16 consultant review</a></p>', 1
), encoding='utf8')
