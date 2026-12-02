const fs = require('fs');
const path = require('path');
const {chromium} = require(process.env.PW_MODULE || 'playwright-core');
const base = process.argv[2];
const build = Number(process.argv[3]);
const out = process.env.CAPTURE_DIR;
const files = fs.readdirSync('.').filter(file => file.endsWith('.html'));
const issues = [];
const results = [];
fs.mkdirSync(out,{recursive:true});
async function main() {
  const binary = process.env.CHROME_PATH ? null : require('@sparticuz/chromium');
  const browser = await chromium.launch({executablePath:process.env.CHROME_PATH || await binary.executablePath(), args:binary ? binary.args.filter(arg => arg !== '--single-process') : []});
  try {
    for (const width of [320,390,768,1440]) {
      const height = width===1440?900:844;
      const context = await browser.newContext({viewport:{width,height},reducedMotion:'reduce'});
      const p = await context.newPage();
      const save = async (name, selector) => {
        if (![390,1440].includes(width)) return;
        const dest=path.join(out,width+'-'+name+'.png');
        if (selector) await p.locator(selector).first().screenshot({path:dest});
        else await p.screenshot({path:dest});
      };
      const check=(ok,label)=>{if(!ok)issues.push({width,label})};
      p.on('pageerror',e=>issues.push({width,error:e.message}));
      p.on('response',r=>{if(r.url().startsWith(base)&&r.status()>=400)issues.push({width,url:new URL(r.url()).pathname,status:r.status()})});
      for(const f of build===4?files:['index.html','jenica.html','consulting.html']){
        const response=await p.goto(base+'/'+f);await p.evaluate(()=>document.fonts.ready);
        check(response.ok(),f+' HTTP');
        check(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),f+' overflow');
        if(build===4&&[390,1440].includes(width))await p.screenshot({path:path.join(out,width+'-page-'+f.slice(0,-5)+'.png'),fullPage:true});
        if(f==='consulting.html') {
          await save('consulting','header');
          for(const name of ['audit.html','services.html','contact.html','index.html'])check(await p.locator('nav a[href="'+name+'"]').count(),name+' consulting link');
        }
        if(f==='index.html'){
          await save('home');await save('cover','.hero-plate');await save('product',build===4?'#editions':'#contents');
          if(build===4){
            check(await p.locator('.gather .doc').count()===5,'five source cards');
            check((await p.locator('.hero-plate img').evaluate(e=>e.currentSrc)).includes('jenica-cover'),'cover reference');
            check(await p.locator('.hero-copy').evaluate(e=>e.getBoundingClientRect().top<innerHeight),'initial product copy');
            check(await p.locator('.gather').evaluate(e=>e.getAnimations({subtree:true}).length===0),'reduced motion');
            await save('offline','#editions');
            if(width<860){
              const menu=p.getByRole('button',{name:'Menu'});
              await menu.focus();await p.keyboard.press('Space');check(await p.locator('#navigation').isVisible(),'menu space opens');
              await p.keyboard.press('Tab');await p.keyboard.press('Shift+Tab');check(await menu.evaluate(e=>e===document.activeElement),'menu Tab reverse');await menu.click();
            }
            if([390,1440].includes(width)){
              await p.emulateMedia({reducedMotion:'no-preference'});await p.reload();
              await p.locator('.records').scrollIntoViewIfNeeded();
              if(width===390)await context.tracing.start({screenshots:true,snapshots:true,sources:false});
              await p.locator('[data-replay]').click();
              const initial=await p.locator('.doc').first().evaluate(e=>getComputedStyle(e).transform);
              await save('initial','.assembly-stage');await p.waitForTimeout(1500);await save('intermediate','.assembly-stage');
              const middle=await p.locator('.doc').first().evaluate(e=>getComputedStyle(e).transform);
              check(initial!==middle,'cards move');
              await p.waitForTimeout(5300);await save('completed','.assembly-stage');
              check(await p.locator('.book').evaluate(e=>Number(getComputedStyle(e).opacity)===1),'book assembled');
              if(width===390)await context.tracing.stop({path:path.join(out,'assembly-trace.zip')});
              await p.emulateMedia({reducedMotion:'reduce'});
            }
          }else{await save('initial','.sequence');await save('offline','#showcase')}
        }
        if(f==='jenica.html'){
          await save('book',build===4?'#editions':'#chapters');
          for(const [label,stage] of [['Engine room','engine'],['Port engine','record'],['Open supporting evidence','evidence']]){
            const ctl=p.locator('.step:visible').getByRole('button',{name:label,exact:true});
            await ctl.focus();await p.keyboard.press('Enter');
            check(await p.evaluate(()=>document.activeElement.id)===stage,stage+' focus');
            check(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),stage+' overflow');
            await save(stage,width<860?'.panel':'.demo-layout');
            if(stage==='record')for(const t of ['4045TFM50','CD4045C038226','Port hull, aft cabin under bunk','John Deere'])check((await p.locator('#record').innerText()).includes(t),'record field '+t);
          }
          check((await p.locator('#evidence').innerText()).includes('02.09.20, page 1'),'document source');
          check((await p.locator('#evidence .note').innerText()).includes('no confirmed connection'),'photo warning');
          if(build===4){
            await p.reload();check(await p.locator('#evidence').isVisible(),'refresh');
            await p.goBack();check(await p.locator('#record').isVisible(),'back');await p.goForward();check(await p.locator('#evidence').isVisible(),'forward');
          }
          await p.getByRole('button',{name:'Return to the equipment record'}).click();check(await p.locator('#record').isVisible(),'return record');
          const q=p.locator('.question').nth(2);await q.click();check((await p.locator('#answer-3').innerText()).includes('no verified link'),'answer three');await save('question','.knowledge');
          await p.locator('#answer-3 [data-show]').click();await p.locator('.return-question').click();
          check(await q.evaluate(e=>document.activeElement===e),'return focus');
          check(await p.locator('#answer-3').isVisible(),'selected answer');
          await save('return','.knowledge');
        }
        results.push({width,height,page:f});
      }
      await context.close();
    }
    fs.writeFileSync(path.join(out,'browser-results.json'),JSON.stringify({browser:browser.version(),build,results,issues},null,2));
    console.log({build,checks:results.length,issues});
    if(issues.length)process.exitCode=1;
  }finally{await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});

