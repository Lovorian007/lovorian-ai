const fs=require('fs'),path=require('path');
const {chromium}=require('playwright-core');
const binary=require('@sparticuz/chromium');
const base=process.argv[2]||'http://127.0.0.1:8767';
const out=process.env.CAPTURE_DIR;fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({headless:true,executablePath:await binary.executablePath(),args:binary.args.filter(arg => arg !== '--single-process')});try{
const rows=[],fail=[],files=fs.readdirSync('.').filter(f=>f.endsWith('.html'));
for(const width of [390,820,1440]){
const p=await b.newPage({viewport:{width,height:width>900?900:844},deviceScaleFactor:1,reducedMotion:'reduce'});
for(const file of files){
const response=await p.goto(base+'/'+file);await p.evaluate(()=>document.fonts.ready);
const result=await p.evaluate(()=>({overflow:document.documentElement.scrollWidth-innerWidth,fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family),form:[...document.forms].map(f=>[f.name,f.getAttribute('action'),f.getAttribute('netlify-honeypot')]),links:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))}));
if(result.overflow>0||response.status()!==200)fail.push([width,file,result.overflow,response.status()]);
for(const href of result.links){if(!href.startsWith('#')&&!href.includes(':')&&!fs.existsSync((href.split('#')[0]||file).replace(/^\//,'')))fail.push(['link',file,href]);}
rows.push({width,file,overflow:result.overflow,fonts:result.fonts,forms:result.form});
const screenshot=async name=>{await p.screenshot({path:path.join(out,width+'-'+name+'.png'),fullPage:true,animations:'disabled'})};
if([390,1440].includes(width))await screenshot(file.slice(0,-5));
if(file==='jenica.html'){
const start=Date.now();
for(const [name,stage] of [['Engine room','engine'],['Port engine','record'],['Open supporting evidence','evidence']]){
const btn=p.locator('.step:visible').getByRole('button',{name,exact:true});await btn.focus();await p.keyboard.press('Enter');
if(await p.evaluate(()=>document.activeElement.id)!==stage)fail.push(['focus',width,stage]);
if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))fail.push(['stage overflow',width,stage]);
if([390,820,1440].includes(width))await screenshot('jenica-'+stage);
}
rows.push({width,automatedMsIncludingCaptures:Date.now()-start});
await p.getByRole('button',{name:'Return to the equipment record'}).click();
if([390,1440].includes(width))await screenshot('return-record');
for(const [i,q] of (await p.locator('.question').all()).entries()){
await q.focus();await p.keyboard.press('Enter');
const answer=p.locator('.answer:visible');
if(await answer.getAttribute('id')!=='answer-'+(i+1))fail.push(['question',width,i]);
if([390,1440].includes(width))await screenshot('ask-'+(i+1));
await answer.locator('[data-show]').click();
if([390,1440].includes(width)&&i===2)await screenshot('linked-evidence');
await p.locator('.return-question').click();
if(!await q.evaluate(e=>document.activeElement===e))fail.push(['return',width,i]);
}
if([390,1440].includes(width)){await screenshot('return-question');for(const d of await p.locator('#chapters details').all()){await d.locator('summary').click();}await screenshot('jenica-chapter-index');}
}
if(file==='index.html'&&[390,1440].includes(width)){
 for(const [name,selector] of [['showcase','.feature'],['records-to-book','.sequence'],['header','.header'],['footer','.footer']])await p.locator(selector).screenshot({path:path.join(out,width+'-'+name+'.png')});
}
if(file==='index.html'&&width<=820){await p.getByRole('button',{name:'Menu'}).click();if(!await p.locator('#navigation').isVisible())fail.push(['menu',width]);}
if(file==='marine-contact.html'){await p.getByRole('button',{name:'Send inquiry'}).click();if(!(await p.locator('#form-error').textContent()))fail.push(['validation',width]);}
}await p.close();}
const n=await b.newPage({javaScriptEnabled:false,viewport:{width:390,height:844}});await n.goto(base+'/jenica.html');if(!await n.locator('#evidence').isVisible()||!await n.locator('#navigation').isVisible())fail.push(['noJS']);
 console.log(JSON.stringify(fail));if(fail.length)process.exitCode=1;
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
